# Solid Edge MCP server

An [MCP](https://modelcontextprotocol.io) server that lets Claude work with **Siemens Solid Edge** (tested with
Solid Edge 2026, v226) through its COM automation API. It attaches to the Solid Edge session you have open.

Status: **v0.14.** Inspection, API documentation, part modelling in ordered and synchronous mode (sketches on
base planes or model faces, extrude/revolve, thin walls, rounds, chamfers, holes, patterns, mirror copies, shell,
draft, rib, loft with guide curves, sweep through several sections, helix/thread, variables), synchronous editing
(3D dimensions, moving/rotating/deleting faces, radii), editing existing features of any part (extents, sizes,
pattern counts/spacing, sketch redraws, rename, reorder, roll back), assemblies (place, move, ground,
mate/align/axial/angle/tangent/centre-plane/gear relations and rigid sets, also to parts inside subassemblies,
interference checks, clearances, assembly patterns incl. along a curve), physical properties (materials, mass, centre of gravity, inertia), drawings (auto-scaled standard views, detail, section (stepped or aligned) and broken-out views,
dimensions, centre marks, hole callouts and hole tables, parts lists with balloons, title-block properties, sheets, PDF/DXF export), document lifecycle,
screenshots and a Python escape hatch.

## Tools

36 tools in four tool sets. Tools that cover several related operations take an `action` argument (for example
`se_occurrences` with `list`, `place`, `move`, `ground` or `delete`).

### Tool sets

The core tools are always loaded. To load only some of the other groups, set `SE_MCP_TOOLSETS` in the MCP
client's server config to a comma-separated list of `part`, `assembly` and `drawing` (default: all):

```json
{ "mcpServers": { "solid-edge": { "command": "D:\\solid-edge-mcp\\.venv\\Scripts\\python.exe",
    "args": ["-m", "solid_edge_mcp"], "env": { "SE_MCP_TOOLSETS": "part,drawing" } } } }
```

All tools together advertise about 60k characters of schema (roughly 15k tokens); one tool set with the core
is 25k–33k characters. This matters most for clients that send every tool's schema with each request.

### Core (always loaded)

| Tool | What it does |
|---|---|
| `se_status` | Version, active environment, open documents; `start=true` launches Solid Edge; `selection=true` adds the current selection |
| `se_document` | `new` (part / sheet metal / assembly / draft, optional template; parts ordered or synchronous), `open`, `activate`, `save` (in place or Save As; won't overwrite without `overwrite=true`), `close` (refuses unsaved changes unless `save` or `discard_changes`), `export` (STEP, IGES, Parasolid, JT, STL, 3MF, PDF, DXF/DWG, images… by extension) |
| `se_document_info` | Type, path, dirty flag, counts (features/volume, occurrences, sheets…) |
| `se_properties` | `list` file properties by property set; `set` them by name: Title, Author, Document Number, Revision, … or custom ones (drawing title blocks show them) |
| `se_variables` | `list` the variable table (dimensions + user variables, SI and display values, formulas); `set` a dimension or variable (exact name) with a formula (`"25 mm"`, `"Width/2"`), e.g. a sketch dimension like `plate_width`, or create a user variable; a change that makes features fail is undone |
| `se_screenshot` | Image of a part/assembly (named view, cropped) or a draft sheet. Captures Solid Edge's viewport (the user's camera is restored), or, while Solid Edge is minimized, renders the model offscreen. The active document and sheet stay as they were. `save_to` writes a `.png` (an existing file only with `overwrite`) |
| `se_api` | `search` the 2026 COM API (types, members, enum values); `describe` a type/member/enum: signature, enum values, SDK remarks and VB.NET/C# example |
| `se_inspect` | Read-only object explorer over any dotted path (`ActiveDocument.Models.Item(1).Body`, `Documents.Item("gear.par")...` for a document by name) |
| `se_run_python` | Run Python on the COM thread with `app`/`doc` bound, for anything not covered by the tools |
| `se_help` | Detailed guidance by topic: modelling, synchronous, assembly, drawing, scripting, toolsets |

### Part (`part`)

| Tool | What it does |
|---|---|
| `se_features` | Works on any part, also ones not built with these tools. `list` features in PathFinder order with type, status, suppression, ordered/sync; `info` on one feature: extent, parameters, its own and its sketch's dimensions (variable names for `se_variables`); `edit` an extrude/cut (distance, direction, through all), revolve angle, hole depth, round radius, chamfer setback, shell/rib thickness, draft angle or pattern counts/spacing (undone if it makes features fail); `edit_sketch` redraws an extrude's or cut's sketch with new shapes (restored if features fail); `rename`; `reorder` before/after another feature; `rollback` to a feature (new features go in after it) and forward again; `delete`; `suppress` / unsuppress (both name the features that fail as a result); `mode` shows or switches ordered / synchronous modelling |
| `se_part_geometry` | Per body: bounding box, size, volume, face/edge counts, stored physical properties |
| `se_extrude` | Sketch closed shapes on a plane (rectangle, circle, polygon, regular polygon, slot, line/arc path; inner loops become holes) and add or cut material: finite, symmetric or through-all; `thin_wall` makes a tube-like wall inside the outline. Rectangles, circles and slots get driving sketch dimensions (named after the shape's `name`), so the part can be resized later with `se_variables`; in a synchronous part they become 3D dimensions |
| `se_revolve` | Same shapes revolved about an axis line in the sketch, add or cut |
| `se_edges` | `list` body/feature edges with ids, geometry, end points, circle centres; `round` / `chamfer` edges chosen by id or filter (feature, geometry, axis direction, box, circle radius) |
| `se_hole` | Simple, counterbore, countersink or tapped (ISO metric `M8`…) holes at sketch points on a plane: through-all or blind with drill-point angle; drills into the body automatically, several points become one feature |
| `se_pattern` | Rectangular (count/spacing along the plane's u and v) or circular (count, angle, center) pattern of features |
| `se_mirror` | Mirror features about a base plane or a plane offset from it |
| `se_face_feature` | `shell`: hollow the body to a wall thickness (inside or outside), leaving chosen faces open; `draft`: tilt side faces by an angle about a neutral plane or face, tapering inward or outward |
| `se_sketch_feature` | `loft` through two or more sections, optionally steered by guide curves (add, cut, or the base body); `sweep` one or more sections along an open line/arc path (add, cut, or the base body); `rib` along an open path, extended to meet the body; `helix`: a coil or thread groove from one section about an axis (two of pitch, turns, height; right/left hand) |
| `se_sync_edit` | Synchronous parts: `dimensions` lists the 3D dimensions; `set_dimension` drives one (which side moves: origin / measure / symmetric); `move` faces along their normal or a direction; `rotate` faces about an axis; `radius` grows or shrinks cylinders, cones, spheres; `delete` faces (holes, rounds, bosses) and heal the body |
| `se_list_faces` | Faces of a part or occurrence with ids, outward normals, plane offsets, cylinder axes/radii (assembly coordinates for occurrences; parts inside subassemblies by path `sub.asm:1/plate.par:1`); filter by geometry, normal, radius. Also in `assembly` |
| `se_physical_properties` | Mass, volume, area, centre of gravity, inertia (about the origin, principal) of a part or assembly; sets a part's material from Solid Edge's libraries or a density; lists library materials; flags assembly parts without density. Also in `assembly` |

### Assembly (`assembly`)

| Tool | What it does |
|---|---|
| `se_occurrences` | `list` the component tree (files, transforms, BOM flags); `place` a part/subassembly file at a position and rotation (first one grounded); `move` (absolute or relative); `ground` / unground; `delete` |
| `se_relations` | `add` mate / align planar faces or reference planes (with offset), axial-align cylinders, angle between planes, tangent (cylinder on a face), centre plane (a face, or the middle of a pair, centred between a pair), gear (ratio or teeth) and rigid sets; elements may be on parts inside subassemblies; the second occurrence moves and is ungrounded; unsolvable relations are rolled back. `list` with offsets, angles and solve status; `delete` by index |
| `se_check_interference` | Whole assembly, or occurrences against the others / the visible ones / a list / each other (parts inside subassemblies by path): status, interfering pairs, interference volume and centre |
| `se_assembly_pattern` | Copy occurrences along a part's feature pattern (pins into every hole) or onto other occurrences of a part, or along a curve of lines and arcs at fixed spacing; list; delete with its copies (and the curve's sketch) |
| `se_measure` | Minimum distance (clearance) between two occurrences, faces or planes, with the closest points; subassemblies measured part by part |

### Drawing (`drawing`)

| Tool | What it does |
|---|---|
| `se_create_drawing` | New draft of a saved part/assembly: standard views (default front, top, right, iso) projected for the template's standard, laid out clear of the title block, at the largest ISO scale that fits; optional model dimensions and centre marks/lines |
| `se_drawing_info` | Sheets (size, background), views (orientation, scale, position/box in paper mm, model, source view, cutting lines), dimensions, parts lists and hole tables |
| `se_drawing_view` | `add` a base view (model + orientation), projected view (parent + orientation/fold), detail view (parent + center + radius; independent, so it can be dimensioned) or section view (parent + cutting line, straight or stepped, labelled A-A, B-B…, placed in line with the parent for the projection standard; aligned or section-only); `edit` (move, rescale with projected children following, caption, add/remove broken-out sections); `delete` (a section view with its cutting line); `update` out-of-date views after model changes |
| `se_list_view_geometry` | A view's lines/circles/arcs with ids, sheet positions and model sizes |
| `se_dimension` | `add` overall width/height, length, diameter, radius, distance (horizontal/vertical/aligned), placed outside the view; centre marks/lines, centre marks on chosen circles, hole callouts (Solid Edge's hole text, laid out outside the view); the model's own dimensions. `delete` by index |
| `se_parts_list` | Parts list (BOM) for the assembly in a view, with item balloons laid out around the view; saved settings, columns, item numbering, balloons on other views; edit, delete |
| `se_hole_table` | Hole table for a view's holes or chosen ones, origin at a hole or corner, placed clear of the views; delete |
| `se_sheet` | Add, resize, rename or activate sheets (applies the matching title-block background); editing a sheet doesn't make it the active one unless asked |

Export drawings with `se_document` action `export` to `.pdf`, `.dxf` or `.dwg`.

External threads on cylinders are not available: Solid Edge's API refuses them (threaded holes are, through
`se_hole`).

Version 0.12 merged the earlier single-purpose tools into these (for example `se_place_part` became
`se_occurrences` action `place`, `se_add_relation` became `se_relations` action `add`); see the
[roadmap](roadmap.md) for the full mapping.

Sketch planes (`plane`): `top` / `front` / `right` (plus a parallel `offset`), a reference plane name, or a planar
face of the body: `face:+z` is the outermost face pointing +Z (also `-z`, `+x`, `-x`, `+y`, `-y`), `face:<id>` a
face from `se_list_faces`. On a face parallel to a base plane the sketch keeps model coordinates (top/bottom
`[x, y]`, front/back `[x, z]`, left/right `[y, z]`); on an inclined face `u` runs horizontally along it and `v` up
the slope, from the face centre. A face's normal points out of the body (cuts default into it), and the sketch
stays attached to the face, so it follows later changes to the model.

Modelling tools take lengths in `units` (default mm) and angles in degrees. Each feature call is atomic: if Solid
Edge rejects the profile or the feature comes out failed (e.g. a cut that misses the body), everything the call
created is deleted again and the reason is returned. `se_hole` and `se_pattern` check the result the same way (a
hole that misses the body or a pattern copy off the part is an error, not a silent no-op).

`document` arguments take a name (`"Part2"`, `"bracket.par"`), full path or 1-based index; default is the
active document. Values are SI (meters, radians, kg) with formatted display-unit strings alongside.

## Contents

- [`src/solid_edge_mcp/`](src/solid_edge_mcp/): the server.
- [`docs/`](docs/README.md): research and reference material for the server: object model guides, Python/COM
  recipes, design notes, generated API reference, and community samples.
- [`tools/`](tools/): scripts that generate the reference docs (`dump_typelibs.py`, `crawl_sdk.py`).
- [`tests/`](tests/): live tests (read-only smoke test, and modelling, hole/pattern, assembly and drawing tests on
  scratch documents).
- [`evals/`](evals/full-eval.md): an agent-run evaluation: a prompt that has an agent build a nine-part product,
  an assembly and two drawings with every tool, check the results and report bugs and inconsistencies.

The mirrored Siemens SDK help (`docs/sdk-2022/`) is not committed. See [docs/SOURCES.md](docs/SOURCES.md) for how
to regenerate it locally. Without it the server still works; `se_api` action `describe` then returns type-library
signatures only, without remarks and examples.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e .
.\.venv\Scripts\python tools\crawl_sdk.py both 2022 "$env:TEMP\se_sdk_2022"   # optional: SDK help mirror (~30 min)
```

Claude Code picks the server up from [`.mcp.json`](.mcp.json) in this folder (approve it when prompted).
For other clients, run `D:\solid-edge-mcp\.venv\Scripts\python.exe -m solid_edge_mcp` over stdio.

## Testing

With Solid Edge running and a part open, run every suite with one command:

```powershell
.\.venv\Scripts\python tests\run_all.py              # all suites over stdio, ~6 min; summary + failing checks
.\.venv\Scripts\python tests\run_all.py --only draft,drawing_content   # a subset (--skip, --list, --failfast)
```

Each suite runs in its own process with a log under `%TEMP%\se_mcp_test_logs`; the runner checks between suites
that Solid Edge still responds and that nothing was left open, and exits with the number of suites that failed.
Or run a suite on its own:

```powershell
.\.venv\Scripts\python tests\test_tools.py              # tool sets and argument checks, no Solid Edge needed
.\.venv\Scripts\python tests\test_worker.py             # stuck calls, dialog boxes, error texts; no Solid Edge needed
.\.venv\Scripts\python tests\test_live.py               # read-only tools, in-process MCP client
.\.venv\Scripts\python tests\test_live.py --stdio       # same, launching the server as a subprocess
.\.venv\Scripts\python tests\test_modeling.py --stdio   # builds a bracket in a NEW part, checks volumes, closes it
.\.venv\Scripts\python tests\test_features.py --stdio   # holes, patterns, mirror on a NEW plate, exact volumes, closes it
.\.venv\Scripts\python tests\test_faces.py --stdio      # features on all six faces + an inclined face, associativity
.\.venv\Scripts\python tests\test_shapes.py --stdio     # shell, draft, rib, loft (guides), sweep in NEW parts, exact volumes
.\.venv\Scripts\python tests\test_part_extras.py --stdio # helix, thin walls, pattern edits, sketch redraws
.\.venv\Scripts\python tests\test_sync.py --stdio       # synchronous parts: 3D dimensions, face edits, guards
.\.venv\Scripts\python tests\test_editing.py --stdio    # feature info/edit/rename/reorder/rollback, undo of failing edits
.\.venv\Scripts\python tests\test_sketch_dims.py --stdio # named sketch dimensions, resized via se_variables
.\.venv\Scripts\python tests\test_real_files.py --stdio # read-only tools on 17 Siemens training files, info on every feature
.\.venv\Scripts\python tests\test_assembly.py --stdio   # plate + pins in %TEMP%\se_mcp_asm_test, mates, closes it
.\.venv\Scripts\python tests\test_assembly_advanced.py --stdio # interference, patterns, subassembly faces, angle/tangent
.\.venv\Scripts\python tests\test_assembly_extras.py --stdio # rigid sets, centre-plane/gear relations, subassembly interference, curve patterns
.\.venv\Scripts\python tests\test_physical.py --stdio   # materials, mass/cog/inertia, assembly totals, clearances
.\.venv\Scripts\python tests\test_draft.py --stdio      # drawing of a plate in %TEMP%\se_mcp_draft_test, PDF/DXF, closes it
.\.venv\Scripts\python tests\test_drawing_content.py --stdio # sections, centre marks, detail dims, properties, parts list
.\.venv\Scripts\python tests\test_drawing_extras.py --stdio # hole callouts/tables, aligned/broken-out sections, parts list options
.\.venv\Scripts\python tests\test_drawing_layout.py --stdio # dimension sides, free-space view placement, balloons, parts list order
.\.venv\Scripts\python tests\test_readouts.py --stdio       # exact boxes, field names, hole info, sheets, section read-outs
.\.venv\Scripts\python tests\test_messages.py --stdio       # error messages, inspect by name, run_python, conventions, sizes
.\.venv\Scripts\python tests\test_clean_reads.py --stdio    # reads, screenshots and exports leave saved documents unchanged
```

`test_modeling.py` never touches your open documents: `--keep` leaves its part open, and `--out DIR` sets where the
screenshot and STEP export go (default `%TEMP%`).

## When Solid Edge doesn't answer

A COM call waits for as long as Solid Edge shows a dialog box, and nothing can interrupt it. The server handles
this in three ways:

* Inside a write operation, a message box whose only button is OK (for example "The requested modification cannot
  be made") is acknowledged and its text becomes the tool's error (or `solid_edge_messages` in the result).
* Any other box that appears during a call (a Yes/No question, or any box during a read) is left for you to answer.
  After 20 s the tool call fails with the box's text and buttons instead of hanging.
* While that call is still blocked, further tool calls fail at once with the same explanation; calls that were
  waiting in the queue are dropped, so nothing runs later unasked. Answer the dialog in Solid Edge and retry.

`SE_MCP_DIALOG_TIMEOUT` (seconds, default 20, 0 = off) sets how long a dialog may block a call before it is
reported; `SE_MCP_CALL_TIMEOUT` (default 300) is the limit for one call without a dialog. Boxes that were already
open before a call are never touched.

### Agent evaluation

[`evals/full-eval.md`](evals/full-eval.md) is a prompt for a periodic end-to-end evaluation. Give it to an agent
that has this server connected, with Solid Edge running: "Run the evaluation in `evals/full-eval.md`". The agent
works from the tool descriptions alone, checks about a hundred steps against analytic values
(`evals/expected_values.py`), covers every tool and action, and writes a scored report with findings to
`evals/reports/`. It takes one to two hours and only touches documents it creates.

## Design

* [`com_worker.py`](src/solid_edge_mcp/com_worker.py) — one STA thread owns the COM connection; tool calls are
  queued to it (Solid Edge proxies can't be shared across threads). Reconnects if Solid Edge restarts, and reports
  a call that Solid Edge doesn't finish (see above) instead of hanging.
* [`dialogs.py`](src/solid_edge_mcp/dialogs.py) — finds the Solid Edge process's dialog boxes through Win32 (works
  while COM is blocked); the guard that acknowledges OK-only boxes during write operations.
* [`message_filter.py`](src/solid_edge_mcp/message_filter.py) — an OLE `IMessageFilter` (ctypes) so calls that
  Solid Edge rejects while busy are retried by COM instead of failing.
* [`inspect_ops.py`](src/solid_edge_mcp/inspect_ops.py) — the read-only operations.
* [`model_ops.py`](src/solid_edge_mcp/model_ops.py) — sketches (base planes and model faces, with a coordinate
  map for face planes), features, edges, variables (with rollback).
* [`sketch_dims.py`](src/solid_edge_mcp/sketch_dims.py) — driving dimensions and relations for generated sketches
  (sizes, positions from the projected base planes, horizontal/vertical, slot tangency).
* [`doc_ops.py`](src/solid_edge_mcp/doc_ops.py) — document lifecycle, screenshots, `se_run_python`.
* [`render.py`](src/solid_edge_mcp/render.py) — offscreen renderer for part/assembly screenshots while Solid Edge
  is minimized: STL export + B-rep edges, drawn with Pillow (depth buffer, hidden edges removed).
* [`feature_ops.py`](src/solid_edge_mcp/feature_ops.py) — holes (hole data, threads, auto direction), patterns
  and mirror copies, each checked and rolled back on failure.
* [`shape_ops.py`](src/solid_edge_mcp/shape_ops.py) — shell, draft, rib, loft (guide curves), sweep, helix.
* [`edit_ops.py`](src/solid_edge_mcp/edit_ops.py) — editing existing features: extents, sizes, pattern layouts,
  sketch redraws, rename, reorder, roll back.
* [`sync_ops.py`](src/solid_edge_mcp/sync_ops.py) — synchronous modelling: mode, 3D dimensions, face moves /
  rotations / radii / deletes.
* [`asm_ops.py`](src/solid_edge_mcp/asm_ops.py) — occurrences, faces in assembly coordinates, relations.
* [`draft_ops.py`](src/solid_edge_mcp/draft_ops.py) — drawings: view layout and auto-scale, projection detection,
  view geometry, dimensions. Draft screenshots render a temporary PDF export (pypdfium2), so they work while
  Solid Edge is minimized.
* The COM connection is always late-bound (`win32com.client.dynamic`), so a makepy/gen_py cache on the machine
  can't change how calls behave.
* [`api_docs.py`](src/solid_edge_mcp/api_docs.py) — search/describe over [`docs/`](docs/README.md)
  (type-library dump + SDK help mirror). Set `SE_MCP_DOCS` to relocate the docs folder.

See [`roadmap.md`](roadmap.md) for what's done and what's next, and
[`docs/guides/04-mcp-design-notes.md`](docs/guides/04-mcp-design-notes.md) for design notes.
