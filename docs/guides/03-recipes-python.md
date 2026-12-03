# Recipes (Python ports of SDK samples)

Python translations of the VB/C# samples in the SDK help ([`../sdk-2022/`](../sdk-2022/)) and the community repos
([`../community/`](../community/)). **⚠️ None of these have been run yet** — they are a starting point for the MCP
server's tool implementations and will be verified (and this note updated) as each tool is built.

All lengths are meters, all angles radians. Constants are given as literal values with their names in comments
(look them up in [`SolidEdgeConstants/enums.md`](../api-reference/SolidEdgeConstants/enums.md)).

```python
import math, pythoncom, win32com.client
from win32com.client import VARIANT
app = win32com.client.GetActiveObject("SolidEdge.Application")
```

## Documents

```python
part   = app.Documents.Add("SolidEdge.PartDocument")        # uses the default template
sm     = app.Documents.Add("SolidEdge.SheetMetalDocument")
asm    = app.Documents.Add("SolidEdge.AssemblyDocument")
draft  = app.Documents.Add("SolidEdge.DraftDocument")
doc    = app.Documents.Open(r"C:\data\bracket.par")

doc.Save()
doc.SaveAs(r"C:\data\bracket_copy.par")
doc.SaveAs(r"C:\out\bracket.stp")            # export picks translator by extension (.stp .igs .x_t .jt .stl .pdf .dxf .dwg)
doc.Close(False)                              # SaveChanges=False
```

Document type of whatever is active: `app.ActiveDocumentType` (1 part, 2 draft, 3 assembly, 4 sheet metal, 6 weldment).
Reading files without opening Solid Edge's UI: `SolidEdge.FileProperties` (properties) or `RevisionManager.Application`
(links/where-used) — see the [`RevisionManager`](../api-reference/RevisionManager/README.md) reference.

## Sketch a profile and extrude the base feature

From the SDK `Models.AddFiniteExtrudedProtrusion` sample:

```python
doc = app.Documents.Add("SolidEdge.PartDocument")
top = doc.RefPlanes.Item(1)                                   # 1 = Top (XY), 2 = Right (YZ), 3 = Front (XZ)
profile = doc.ProfileSets.Add().Profiles.Add(top)

w, h = 0.100, 0.050                                           # 100 x 50 mm rectangle
lines = profile.Lines2d
l1 = lines.AddBy2Points(0, 0, w, 0)
l2 = lines.AddBy2Points(w, 0, w, h)
l3 = lines.AddBy2Points(w, h, 0, h)
l4 = lines.AddBy2Points(0, h, 0, 0)
rel = profile.Relations2d
for a, b in ((l1, l2), (l2, l3), (l3, l4), (l4, l1)):
    rel.AddKeypoint(a, 1, b, 0)       # end of a (igLineEnd=1) to start of b (igLineStart=0)
status = profile.End(1)                                       # ProfileValidationType igProfileClosed
assert status == 0, "profile not closed"

profiles = VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH, [profile])
model = doc.Models.AddFiniteExtrudedProtrusion(1, profiles, 2, 0.020)   # 2 = igRight, 20 mm
profile.Visible = False
```

Circles: `profile.Circles2d.AddByCenterRadius(x, y, r)`. Arcs: `profile.Arcs2d.AddByCenterStartEnd(cx, cy, sx, sy, ex, ey)`.

## Add features to an existing model

```python
model = doc.Models.Item(1)
# cut a through-all hole from a circle sketched on a plane offset 20 mm above Top
plane = doc.RefPlanes.AddParallelByDistance(doc.RefPlanes.Item(1), 0.020, 2)   # 2 = igNormalSide
prof = doc.ProfileSets.Add().Profiles.Add(plane)
prof.Circles2d.AddByCenterRadius(0.05, 0.025, 0.008)
prof.End(1)
cut = model.ExtrudedCutouts.AddThroughAll(prof, 1, 2)   # ProfileSide (igLeft=1/igRight=2: material side), ProfilePlaneSide
# second protrusion on top of the base
boss = model.ExtrudedProtrusions.AddFinite(prof, 2, 2, 0.010)
```

Rounds/chamfers take edges: `model.Rounds.Add(NumberOfEdgeSets, EdgeSetArray, RadiusArray, …)` — edges come from
`feature.Edges(igQueryAll)` or `model.Body.Edges(...)`. See [`Rounds`](../sdk-2022/reference/SolidEdgePart/Rounds.md).

## Variables (dimensions & user variables)

```python
vars_ = doc.Variables
for v in vars_.Query("*"):                        # VariableList
    print(v.DisplayName, v.Value, v.Formula)
vars_.Add("Thickness", "5 mm")                     # formula text is in display units; Value is in meters
vars_.Edit("Thickness", "8 mm")
```

`Query(pattern, NamedBy, VarType, CaseInsensitive)` — `VarType` filters dimensions vs. variables
(`VariableVarType`: 1 dimensions, 2 variables, 3 both).

## File properties

```python
props = doc.Properties                              # PropertySets
summary = props.Item("SummaryInformation")
print(summary.Item("Title").Value)
custom = props.Item("Custom")
try:
    custom.Item("Supplier").Value = "ACME"
except pythoncom.com_error:
    custom.Add("Supplier", "ACME")
props.Save()
```

Property sets: `SummaryInformation`, `DocumentSummaryInformation`, `ExtendedSummaryInformation`,
`ProjectInformation`, `MechanicalModeling`, `Custom`.

## Physical properties / mass

```python
model = doc.Models.Item(1)
# ComputePhysicalProperties(Density kg/m^3, Accuracy 0..1, [out] Volume, Area, Mass, CoG[3], CoV[3],
#                           GlobalMoI[6], PrincipalMoI[3], PrincipalAxes[9], RadiiOfGyration[3], RelAccuracy, Status)
r = model.ComputePhysicalProperties(7850.0, 0.99, 0.0, 0.0, 0.0,
                                    [0.0]*3, [0.0]*3, [0.0]*6, [0.0]*3, [0.0]*9, [0.0]*3, 0.0, 0)
volume, area, mass, cog = r[0], r[1], r[2], r[3]
# Simpler: model.Body.Volume (m^3); assemblies: asm.PhysicalProperties
```

## Bounding box & topology

```python
body = model.Body
mn, mx = body.GetRange([0.0]*3, [0.0]*3)
faces = body.Faces(1)            # igQueryAll=1 (igQueryPlane=6, igQueryCylinder=10 …)
for i in range(1, faces.Count + 1):
    f = faces.Item(i)
    print(f.Area, f.Type)        # Type: GNTTypePropertyConstants
```

## Assemblies

```python
asm = app.Documents.Add("SolidEdge.AssemblyDocument")
occ1 = asm.Occurrences.AddByFilename(r"C:\data\base.par")
occ2 = asm.Occurrences.AddWithTransform(r"C:\data\pin.par", 0.05, 0.0, 0.02, 0.0, 0.0, math.pi/2)
for i in range(1, asm.Occurrences.Count + 1):
    o = asm.Occurrences.Item(i)
    print(o.Name, o.OccurrenceFileName, o.GetTransform())
```

Mates use `asm.Relations3d.AddPlanar / AddAxial / AddGround` with topology references built by
`occ.CreateTopologyReference(face)` — see [`Relations3d`](../sdk-2022/reference/SolidEdgeAssembly/Relations3d.md).

## Drafts

```python
draft = app.Documents.Add("SolidEdge.DraftDocument")
sheet = draft.ActiveSheet
link = draft.ModelLinks.Add(r"C:\data\bracket.par")
# AddPartView(ModelLink, ViewOrientationConstants, Scale, x, y, PartDrawingViewTypeConstants)
front = sheet.DrawingViews.AddPartView(link, 4, 1.0, 0.10, 0.15, 0)     # igFrontView=4, sePartDesignedView=0
top = sheet.DrawingViews.AddByFold(front, 1, 0.10, 0.25)                 # igFoldUp=1 (FoldTypeConstants)
draft.SaveAs(r"C:\out\bracket.pdf")
```

## Selection & UI

```python
ss = app.ActiveSelectSet
for i in range(1, ss.Count + 1):
    print(ss.Item(i))
app.StartCommand(constant)       # SolidEdgeCommandConstants / PartCommandConstants – runs a UI command
view = app.ActiveWindow.View
view.Fit()
```
