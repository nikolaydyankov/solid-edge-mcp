# Notes for the Solid Edge MCP server

Implications of the API research for the server design. Not a spec yet — a checklist to start from.

## Runtime constraints

* **Windows only, same machine as Solid Edge.** Out-of-process COM (`SolidEdge.Application`). Python + pywin32
  is viable (verified: `GetActiveObject` → `Version 226.00.01.04`).
* **One STA worker thread** owns the `Application` proxy; MCP handlers enqueue work to it
  ([threading notes](02-python-com-automation.md#threading-com-apartments-️-important-for-the-mcp-server)).
* **Busy/rejected calls**: register an `IMessageFilter` or retry `RPC_E_CALL_REJECTED` / `RPC_E_SERVERCALL_RETRYLATER`.
* **Modal dialogs block everything** — set `DisplayAlerts = False` around tool calls and restore it after.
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

## Open questions to verify against the live app

* SAFEARRAY(Object) marshalling for `Models.AddFiniteExtrudedProtrusion` & friends from pywin32.
* Whether late binding (`Dispatch`) returns out-parameters correctly for objects typed `Object`, or whether
  makepy + `CastTo` is required.
* Fastest way to get a viewport image for the model (for visual feedback to the LLM).
* Event sinks (`DocumentEvents`, `ApplicationEvents`) — useful for change notifications, but need a message pump on
  the STA thread.
