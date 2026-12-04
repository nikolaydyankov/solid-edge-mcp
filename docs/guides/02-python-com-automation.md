# Driving Solid Edge from Python (pywin32)

Solid Edge's official samples are VB.NET/C#, but the API is plain COM automation, so Python via
[pywin32](https://github.com/mhammond/pywin32) works. This page collects what the MCP server needs to get right.

Status legend: ✅ verified on this machine (Solid Edge 2026, v226.00.01.04, Python 3.13, pywin32) ·
⚠️ from SDK docs / COM rules, not yet exercised from Python here.

## Connecting ✅

```python
import pythoncom, win32com.client

# attach to the running session (fails with com_error if Solid Edge isn't running)
app = win32com.client.GetActiveObject("SolidEdge.Application")
print(app.Version)                    # '226.00.01.04'  (226 = Solid Edge 2026)
doc = app.ActiveDocument
print(doc.Name, doc.Type)             # 'Part2', 1  (1 = igPartDocument)

# or start a new instance ⚠️
app = win32com.client.Dispatch("SolidEdge.Application")
app.Visible = True
```

Late binding (`GetActiveObject`/`Dispatch`, no makepy) is enough for most work ✅: pywin32 reads each object's type
info, so out-parameters come back as tuples, and `obj._oleobj_.GetTypeInfo().GetDocumentation(-1)[0]` gives the
COM interface name (`PartDocument`, `ExtrudedProtrusion`, `Body`…). The `Type` property returns an `ObjectType` /
`FeatureTypeConstants` code that maps back to a name through the constants library.

`Documents.Item(i)` and every other collection are **1-based**. Iterating a collection with `for x in coll`
uses `_NewEnum` and works for most collections ⚠️; `for i in range(1, coll.Count + 1): coll.Item(i)` always works.

## Early binding & constants ⚠️

Generate makepy wrappers once so you get constants, proper out-parameters and faster calls:

```python
from win32com.client import gencache, constants

# LIBIDs of the Solid Edge type libraries (all version 1.0, LCID 0) – from api-reference/json/_index.json
SE_LIBS = {
    "SolidEdgeFramework":        "{8A7EFA3A-F000-11D1-BDFC-080036B4D502}",
    "SolidEdgeFrameworkSupport": "{943AC5C6-F4DB-11D1-BE00-080036B4D502}",
    "SolidEdgePart":             "{8A7EFA42-F000-11D1-BDFC-080036B4D502}",
    "SolidEdgeAssembly":         "{3E2B3BD4-F0B9-11D1-BDFD-080036B4D502}",
    "SolidEdgeDraft":            "{3E2B3BDC-F0B9-11D1-BDFD-080036B4D502}",
    "SolidEdgeGeometry":         "{3E2B3BE1-F0B9-11D1-BDFD-080036B4D502}",
    "SolidEdgeConstants":        "{C467A6F5-27ED-11D2-BE30-080036B4D502}",
}
for libid in SE_LIBS.values():
    gencache.EnsureModule(libid, 0, 1, 0)

app = gencache.EnsureDispatch("SolidEdge.Application")
constants.igPartDocument   # -> 1
```

Equivalent one-off from the shell: `python -m win32com.client.makepy "C:\Program Files\Siemens\Solid Edge 2026\Program\Part.tlb"`.

Caveats:
* Many properties are typed `Object`/`IDispatch` in the type library (e.g. `Application.ActiveDocument`,
  `Document.Variables`, `Model.Body`). With early binding you may need
  `win32com.client.CastTo(obj, "PartDocument")` to get the typed wrapper.
* The constants library has 745 enums (see [`api-reference/SolidEdgeConstants/enums.md`](../api-reference/SolidEdgeConstants/enums.md));
  hard-coding the needed values in the MCP server (or loading them from `api-reference/json/SolidEdgeConstants.json`)
  avoids depending on makepy cache state.

## Units ⚠️ (documented)

The API always uses SI "database units": **meters, radians, kilograms**. 25 mm → `0.025`; 90° → `math.pi/2`.
Convert user input with `doc.UnitsOfMeasure.ParseUnit(UnitTypeConstants.igUnitDistance (=1), "25 mm")`, and format
with `FormatUnit(1, 0.025)`.

## Out parameters and arrays (out-params ✅, object arrays ⚠️)

The type library marks by-reference outputs (`[out]` in [`api-reference`](../api-reference/README.md)). pywin32 returns
them as a tuple instead of mutating arguments; pass placeholders for `[in,out]` arrays:

```python
# Occurrence.GetTransform(OriginX, OriginY, OriginZ, AngleX, AngleY, AngleZ) – all [out]
x, y, z, ax, ay, az = occ.GetTransform()

# Body.GetRange(MinRangePoint[3], MaxRangePoint[3]) – in/out SAFEARRAY(Double)
mn, mx = body.GetRange()          # ✅ late binding (plain Dispatch) returns ((x,y,z), (x,y,z)); placeholders optional

# Model.ComputePhysicalProperties(Density, Accuracy, …11 outputs…)
res = model.ComputePhysicalProperties(7850.0, 0.99, ...)  # check arity against the reference page
```

`[in]` arrays of objects (e.g. `Models.AddFiniteExtrudedProtrusion(NumberOfProfiles, ProfileArray, ...)`, typed
`SAFEARRAY(Object)*`) may need an explicit VARIANT:

```python
from win32com.client import VARIANT
profiles = VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH, [profile])
model = doc.Models.AddFiniteExtrudedProtrusion(1, profiles, 3, 0.05)   # 3 = igSymmetric
```

Prefer single-object overloads when they exist (e.g. `ExtrudedProtrusions.AddFinite(Profile, ProfileSide,
ProfilePlaneSide, Depth)`) to sidestep array marshalling.

## Parameterised properties ✅

Some properties take arguments, e.g. `Body.Faces(FaceType)`, `Body.Edges(EdgeType)`. In pywin32 call them like
methods: `body.Faces(1)` (igQueryAll) works with late binding; plain `body.Faces` gives a bound method, not a
collection. With makepy wrappers some appear as `GetFaces(...)`.

## Threading: COM apartments ✅ (important for the MCP server)

* Solid Edge is an out-of-process STA server. The thread that obtains the `Application` pointer owns it.
  Call `pythoncom.CoInitialize()` in that thread, and make **every** COM call from that same thread
  (e.g. one dedicated worker thread fed by a queue; the MCP's async handlers post jobs to it).
* To use an object from another thread you must marshal it
  (`pythoncom.CoMarshalInterThreadInterfaceInStream` / `CoGetInterfaceAndReleaseStream`).

## "Application is busy" / "Call was rejected by callee" ✅

When Solid Edge is busy (recomputing, modal dialog open, user mid-command) calls fail with
`RPC_E_CALL_REJECTED` (0x80010001, `-2147418111`) or `RPC_E_SERVERCALL_RETRYLATER` (0x8001010A).
The SDK's answer is an `IMessageFilter` (see [`sdk-2022/guide/OleMessageFilterUsage.md`](../sdk-2022/guide/OleMessageFilterUsage.md)).
pywin32 does **not** wrap `IMessageFilter`/`CoRegisterMessageFilter`; the server implements one with ctypes in
[`src/solid_edge_mcp/message_filter.py`](../../src/solid_edge_mcp/message_filter.py), registered on its STA worker thread.

## Performance switches ⚠️ (documented on `Application`)

| Property | Use |
|---|---|
| `DelayCompute = True` | defer recompute during batch edits; set back to `False` (triggers compute) |
| `ScreenUpdating = False` | stop redraws during batch edits |
| `Interactive = False` | block user input while automating — always restore in `finally` |
| `DisplayAlerts = False` | suppress modal message boxes (they otherwise block automation) |
| `DoIdle()` | let Solid Edge finish pending work |

## Errors

COM failures surface as `pywintypes.com_error` with `(hresult, text, excepinfo, argerr)`. Solid Edge often
returns `E_FAIL` (`-2147467259`) with an empty description for invalid geometry (e.g. an open profile passed to a
feature). Check return codes too: `Profile.End(igProfileClosed)` returns `0` on success.

## Safety notes for automation against a user's live session

* `GetActiveObject` attaches to the user's session — anything you do happens in their open documents.
  Create new documents for experiments, and never `Save`/`Close` documents you didn't open without asking.
* `Application.Quit()` closes the user's Solid Edge.
* Leave `Interactive`, `ScreenUpdating`, `DisplayAlerts`, `DelayCompute` the way you found them.
