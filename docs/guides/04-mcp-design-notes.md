# Notes for the Solid Edge MCP server

Implications of the API research for the server design. Not a spec yet — a checklist to start from.

## Runtime constraints

* **Windows only, same machine as Solid Edge.** Out-of-process COM (`SolidEdge.Application`). Python + pywin32
  is viable (verified: `GetActiveObject` → `Version 226.00.01.04`).
* **One STA worker thread** owns the `Application` proxy; MCP handlers enqueue work to it
  ([threading notes](02-python-com-automation.md#threading-com-apartments-️-important-for-the-mcp-server)).
* **Busy/rejected calls**: register an `IMessageFilter` or retry `RPC_E_CALL_REJECTED` / `RPC_E_SERVERCALL_RETRYLATER`.
* **Modal dialogs block everything** — set `DisplayAlerts = False` around tool calls and restore it after. Some
  boxes appear anyway: the worker watches the process's dialog boxes during every call (`dialogs.py`),
  acknowledges OK-only boxes inside write operations and reports any other box to the caller instead of hanging.
* **Units**: tools should accept unit strings ("25 mm", "1 in", "30 deg") and convert with
  `UnitsOfMeasure.ParseUnit`, returning both SI and formatted values.

## Two layers of tools

1. **Generic COM layer** (covers the whole API with a handful of tools):
   * `se_api_search(query)` → search the reference JSON (`docs/api-reference/json/`) + SDK mirror text
     for types/members/enums; returns signatures and doc strings.
   * `se_api_describe(type_or_member)` → full signature, parameter docs, remarks, example (from `docs/sdk-2022`).
   * `se_get(path)` / `se_call(path, method, args)` / `se_set(path, prop, value)` over an object-path syntax
     (e.g. `ActiveDocument.Models[1].Body.Volume`) with handles for returned objects, enum-name resolution
     (`"igSymmetric"` → 3) and automatic SAFEARRAY/VARIANT wrapping based on the type library signature.
   * `se_run_python(code)` escape hatch (with `app` bound) for multi-step scripts — gated behind confirmation.
2. **Task tools** for frequent operations, built on the generic layer and verified one by one:
   session/document (`list_documents`, `open`, `new`, `save`, `save_as/export`, `close`), inspection
   (`document_summary`, `feature_tree`, `variables`, `properties`, `physical_properties`, `bounding_box`,
   `selection`), modelling (`sketch_on_plane` with lines/arcs/circles + `extrude`, `revolve`, `cutout`,
   `hole`, `round`, `chamfer`, `pattern`, `edit_variable`), assembly (`list_occurrences`, `place_part`,
   `move_occurrence`, `add_mate`), draft (`create_drawing`, `add_view`, `export_pdf`), and `screenshot`
   (via `View`/`SaveAsImage` or `SolidEdge.SEScreenCapture` — to research).

## Safety defaults

* Attach to the user's running session; never `Quit`, `Close` or `Save` documents the server didn't create
  without an explicit flag.
* Wrap batch edits in `DelayCompute`/`ScreenUpdating` toggles with `try/finally` restore.
* Prefer creating new documents for generated geometry; return the document name so the user can find it.

## Status (v0.13)

The tool surface is 35 tools in four tool sets (core, part, assembly, drawing; `SE_MCP_TOOLSETS` picks which
load). Related operations share one tool with an `action` argument (`se_document`, `se_occurrences`,
`se_relations`, `se_drawing_view`, `se_dimension`, ...), because every advertised schema costs context on every
request in clients that load all tools up front. Long workflow guidance lives in `se_help(topic)` instead of the
server instructions. The advertised schemas are compacted after registration (pydantic's titles and
`anyOf [X, null]` for optional arguments removed); arguments are still validated by the full pydantic model.
The generic `se_get/se_call/se_set` layer was replaced by `se_inspect` (read) + `se_run_python` (write).
The README lists the tools; the roadmap's v0.12 entry maps the old tool names to the new ones. v0.13 added
`se_face_feature` (shell, draft) and `se_sketch_feature` (loft, sweep, rib) as two `kind` tools rather than five,
and editing as `se_features` actions (`info`, `edit`, `rename`, `reorder`, `rollback`) that work on any ordered
part: `info` exposes each feature's dimensions by variable name so `se_variables` can change sizes the `edit`
arguments don't cover. v0.14 added synchronous modelling without a parallel set of feature tools: the existing
tools branch on the document's mode, return the 3D dimensions a consumed sketch became, and one new tool,
`se_sync_edit`, covers what only exists in synchronous mode (driving 3D dimensions, face moves/rotations/radii,
face deletes). Ordered-only actions refuse synchronous features with a pointer to `se_sync_edit`. Synchronous
edits run under a guard that clicks away the modal message boxes Solid Edge opens when it can't make an edit,
so a refused edit becomes an error instead of a COM call that blocks the server until someone clicks OK.

Next: see [`roadmap.md`](../../roadmap.md).

## Answered questions (verified live)

* SAFEARRAY(Object) parameters (`ProfileArray`, `EdgeSetArray`): pass a **plain Python list** of COM objects.
  `VARIANT(VT_ARRAY|VT_DISPATCH, …)` fails ("Objects for SAFEARRAYS must be sequences").
* Late binding returns out-parameters as tuples; no makepy/`CastTo` needed so far.
* Viewport image: `Window.View.SaveAsImage(path)` at window size (~0.15 s), then crop to the model with Pillow.
  `View.ApplyNamedView("Iso"|"Top"|"Front"|"Right"|…)` + `Fit()`; `GetCamera()`/`SetCamera(*cam)` restores the view.
* `Document.Undo()` fails over COM (E_UNEXPECTED), hence the per-call rollback by deleting created objects.

* Assembly relations: `CreateReference(occurrence, face_or_refplane)` + `Relations3d.AddPlanar/AddAxial`;
  occurrences are grounded on placement (see the recipes guide).

* Part/assembly images while minimized: `GetCamera()` is all zeros without a live viewport; `se_screenshot`
  then renders an STL export plus B-rep edges itself (`render.py`; see the recipes guide).
* Draft sheet images: `SheetWindow.SaveAsImage` renders blank while Solid Edge is minimized, so `se_screenshot`
  renders a temporary PDF export of the draft (one page per working sheet) with pypdfium2 instead.
* Draft dimensions attach to `DVLine2d.Reference` (not the DV element); see the recipes guide for placement.

`AssemblyDocument.CheckInterference` works through raw `IDispatch.Invoke` (v0.8, see the recipes). Still open: event sinks (`DocumentEvents`, `ApplicationEvents`) for change notifications.
