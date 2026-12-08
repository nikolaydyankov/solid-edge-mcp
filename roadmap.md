# Roadmap

What the Solid Edge MCP server can do, and what comes next. Update this file whenever a phase lands or priorities
change. API findings behind each item are in [`docs/guides/03-recipes-python.md`](docs/guides/03-recipes-python.md).

## Done

- [x] **API documentation** — type-library dump of all Solid Edge 2026 libraries, mirrored 2022 SDK help, guides
  ([`docs/`](docs/README.md)).
- [x] **v0.1 Inspection** — status, document info, feature tree, variables, properties, part geometry, assembly
  occurrences, selection, object explorer (`se_inspect`), API search/describe.
- [x] **v0.2 Part modelling** — documents (new/open/activate/save/export/close), `se_extrude` / `se_revolve`
  (sketch shapes, add/cut, finite/symmetric/through-all, atomic rollback), edges + rounds/chamfers, variables,
  delete/suppress features, screenshots, `se_run_python`.
- [x] **v0.3 Assemblies** — place/move/ground/delete occurrences, faces in assembly coordinates, mate / align /
  axial relations with rollback.
- [x] **v0.4 Drawings** — auto-scaled standard views with projection detection, base/projected/detail views,
  view geometry, dimensions placed outside the view, sheets, PDF/DXF/DWG export, draft screenshots (work while
  Solid Edge is minimized).
- [x] **v0.5 Holes and patterns** — `se_hole` (simple / counterbore / countersink / ISO metric tapped, blind with
  drill point or through-all, auto drilling direction, several points in one feature), `se_pattern` (rectangular,
  circular, partial arc), `se_mirror`; failed features rolled back. Test: `tests/test_features.py`.
- [x] **v0.6 Sketching on faces** — `plane: "face:+z"` (outermost face in a direction) or `"face:<id>"`
  (`se_list_faces`) in `se_extrude` / `se_revolve` / `se_hole` / `se_mirror` (and `se_pattern` for faces parallel
  to a base plane); associative face planes, model coordinates kept on axis-aligned faces, a defined frame on
  inclined faces, cuts default into the body. Test: `tests/test_faces.py`.
- [x] **v0.6.1 Screenshots while minimized** — `se_screenshot` renders parts and assemblies itself (STL export +
  B-rep edges, Pillow depth buffer) when Solid Edge has no live viewport; `renderer` forces either route.
- [x] **v0.6.2 Sketch dimensions** — rectangles, circles and slots in `se_extrude` / `se_revolve` get driving
  dimensions (size, position from the base planes) and horizontal/vertical/tangent relations; a shape `name`
  gives readable variables (`plate_width`, `plate_x`) to change with `se_set_variable`. Test:
  `tests/test_sketch_dims.py`.
- [x] **v0.6.3 Real files (read-only)** — the read-only tools and both screenshot renderers run on 17 of the
  Siemens training files (parts in mm and inch, sheet metal, assemblies up to the 26-part JigSaw, drawings);
  files are checked unchanged afterwards. Fixes: bodies without a solid skipped, hidden components explained,
  temp-folder leak, mesh edges for big models. Test: `tests/test_real_files.py`.
- [x] **v0.7 Drawing content** — section views (`se_add_drawing_view` + `section_line`: straight or stepped cuts,
  direction of sight, placed in line with the parent for the projection standard; deleting one removes its
  cutting line), centre marks/lines (`se_add_dimension` kind `centerlines`, `se_create_drawing centerlines`),
  model dimensions (kind `model`), detail views created independent so they can be dimensioned, file properties
  for title blocks (`se_set_properties`), parts lists with balloons laid out around the view (`se_parts_list`).
  Test: `tests/test_drawing_content.py`.
- [x] **v0.8 Assemblies, continued** — `se_check_interference` (whole assembly, one set against the others /
  the visible ones / a list / itself; interfering pairs with volume and centre from Solid Edge's report),
  `se_add_relation` kinds `angle` (measure plane picked automatically) and `tangent`, parts inside subassemblies
  addressed by path (`sub.asm:1/plate.par:1`) in `se_list_faces` and `se_add_relation`, `se_assembly_pattern`
  (follow a part's feature pattern, duplicate onto other occurrences, list, delete). Test:
  `tests/test_assembly_advanced.py`.
- [x] **v0.9 Physical properties and measuring** — `se_physical_properties` (mass, volume, area, centre of
  gravity, inertia about the origin and principal moments/axes for parts and assemblies; sets a part's material
  from Solid Edge's libraries or a density; lists library materials; warns about parts without density in
  assemblies), `se_measure` (minimum distance between occurrences, faces or planes, also inside subassemblies).
  Test: `tests/test_physical.py`.
- [x] **v0.10 Drawing and assembly follow-ups** — drawings: hole callouts (`se_add_dimension` kind `hole_callout`:
  Solid Edge's own hole text per circle, laid out outside the view; non-holes skipped), centre marks on chosen
  circles (kind `center_mark`), hole tables (`se_hole_table`: a view's holes or chosen ones, origin at a hole or a
  corner, ISO/ANSI saved settings), parts-list options (saved settings, columns, item start/increment, balloons on
  another view, `edit` action), aligned (Solid Edge: "revolved") and section-only section views, broken-out sections (`se_edit_drawing_view
  broken_out`: rectangle or polygon, depth, remove). Assemblies: `se_add_relation` kinds `rigid_set`,
  `center_plane` (pair of faces centred between a pair) and `gear` (ratio or teeth; rotary/rack/linear),
  interference sets naming parts inside subassemblies (`sub.asm:1/pin.par:1`), `se_assembly_pattern` kind
  `along_curve` (polyline on a base or offset plane, fixed spacing). Blind tapped holes now get a thread as deep as
  the hole. Tests: `tests/test_drawing_extras.py`, `tests/test_assembly_extras.py`.
- [x] **v0.11 Follow-ups** — `section_type: "aligned"` (what Solid Edge calls a revolved section: angled
  cutting-line segments rotated into the fold plane; v0.10 had described it wrongly), centre-plane relations
  with one face, curve patterns with arcs (`{"arc_to", "center"}` segments) and deleting a curve pattern also
  removes its sketch and offset plane. Investigated and not exposed: cam relations, adjustable subassemblies
  (see below). The "pins missing from the iso view" seen in v0.10 was the test fixture: pins wider than their
  holes overlap the plate, and Solid Edge hides the overlapping part's edges in views that don't show edges
  hidden by other parts.

- [x] **v0.12 Tool consolidation** — 56 tools merged into 33, grouped into tool sets (core always loaded;
  `SE_MCP_TOOLSETS=part,assembly,drawing` picks the rest), and compact advertised schemas (no generated titles,
  optional arguments without `anyOf [X, null]`). Advertised size 79.9k -> 49.8k characters for all tools, about
  24k for core + one set; server instructions 3.6k -> 1.8k characters, with the detail moved to `se_help(topic)`.
  Renamed tools (old -> new):
  `se_new_document` / `se_open_document` / `se_activate_document` / `se_save_document` / `se_close_document` /
  `se_export` -> `se_document` action new/open/activate/save/close/export;
  `se_connect` -> `se_status(start=true)`; `se_selection` -> `se_status(selection=true)`;
  `se_set_properties` -> `se_properties` action set; `se_set_variable` -> `se_variables` action set;
  `se_api_search` / `se_api_describe` -> `se_api` action search/describe;
  `se_feature_tree` / `se_delete_feature` / `se_suppress_feature` -> `se_features` action list/delete/suppress;
  `se_list_edges` / `se_round` / `se_chamfer` -> `se_edges` action list/round/chamfer;
  `se_assembly_occurrences` / `se_place_part` / `se_move_occurrence` / `se_ground_occurrence` /
  `se_delete_occurrence` -> `se_occurrences` action list/place/move/ground/delete;
  `se_list_relations` / `se_add_relation` / `se_delete_relation` -> `se_relations` action list/add/delete;
  `se_add_drawing_view` / `se_edit_drawing_view` / `se_delete_drawing_view` / `se_update_drawing_views` ->
  `se_drawing_view` action add/edit/delete/update;
  `se_add_dimension` / `se_delete_dimension` -> `se_dimension` action add/delete.
  Test: `tests/test_tools.py` (no Solid Edge needed).
- [x] **v0.13 More part features, editing existing features** (35 tools) — `se_face_feature` (shell with open
  faces or closed, inside/outside; draft about a neutral plane or face, tapering inward/outward) and
  `se_sketch_feature` (loft through 2+ sections, sweep along an open line/arc path, both add/cut/base body; rib
  along an open path, extended to the body). `se_features` gains `info` (extent, parameters, the feature's own
  and its sketch's dimensions with variable names), `edit` (extrude/cut distance, direction, through all; revolve
  angle; hole depth; round radius; chamfer setback; shell/rib thickness; draft angle; undone when it makes
  features fail), `rename`, `reorder` (moved back when features fail) and `rollback` / roll forward (new features
  go in after the rolled-to feature). These work on any ordered part; `info` runs on every feature of the 8
  training parts. Tests: `tests/test_shapes.py`, `tests/test_editing.py`.
- [x] **v0.14 Synchronous modelling, more part features** (36 tools) — synchronous parts: `se_document` new with
  `mode`, `se_features` action `mode` (show / switch, feature counts per mode), and the feature tools build
  synchronous features in a synchronous part (extrude, cut, revolve, hole, round, chamfer, pattern, mirror,
  shell, draft, rib, loft, sweep, helix), returning the 3D dimensions the consumed sketch became. New tool
  `se_sync_edit`: list and drive 3D dimensions (locked while they drive, edit direction origin / measure /
  symmetric; `se_variables` set works too), move / rotate faces, change cylinder/cone/sphere radii, delete faces
  (heals the body). Ordered-only edits (extent, sketch, reorder, rollback) refuse synchronous features; mixed parts
  work. A modal "cannot be made" box that a sync edit can raise is clicked away and returned as the error instead
  of blocking the server. More part features: `se_sketch_feature` kind `helix` (coil / thread groove from one
  section and an axis: two of pitch, turns, height; right/left hand; base, add, cut), loft `guides` (open paths
  from section to section), sweeps through several sections, `se_extrude thin_wall` (closed outline, wall inside
  it; base or added). `se_features` `edit` changes pattern counts and spacing (rectangular count_u/v,
  spacing_u/v; circular count, angle_deg) and `edit_sketch` redraws an extrude's or cut's sketch (also on faces;
  the old sketch comes back when features fail). Fix: lofts between two polygons failed (origins went over as a
  2D array). Tests: `tests/test_sync.py`, `tests/test_part_extras.py`, `tests/test_shapes.py`.
- [x] **v0.14.1 Code review fixes (behaviour)** — a call that Solid Edge doesn't finish no longer wedges the
  server: every call is watched for new dialog boxes (`dialogs.py`), the caller gets the box's text and buttons
  after 20 s (`SE_MCP_DIALOG_TIMEOUT`) or a timeout explanation after 300 s (`SE_MCP_CALL_TIMEOUT`), later calls
  fail at once while the blocked one is still running, and queued calls are dropped instead of running later.
  OK-only boxes are acknowledged in every write operation (not only synchronous edits) and their text is
  returned. `se_variables` set needs one exact name (a wildcard used to edit the first match) and undoes a change
  that makes features fail; `se_features` delete / suppress name the features that fail as a result.
  `se_screenshot` writes only `.png` files and replaces an existing one only with `overwrite`, and is no longer
  marked read-only; screenshots and `se_sheet` edit leave the active document and sheet as they were. A refused
  `edit_sketch` now really restores a centred rectangle (its construction diagonal was redrawn as an ordinary
  line, which left the feature failed) and says so when the old sketch can't be put back. Tests:
  `tests/test_worker.py` (no Solid Edge needed), `tests/test_part_extras.py`, `tests/test_draft.py`.
  Still open from the review: shared helpers and circular imports, duplicated logic, long positional argument
  lists, no linter or offline unit tests for the pure logic.
- [x] **v0.14.2 Evaluation fixes, batch 1 (wrong results reported as success)** — the six S2 findings of the
  first full evaluation (`evals/reports/2026-12-07-v0.14.1-d08f71f.md`, plan next to it). `se_hole_table`: on a
  view whose lower-left corner is rounded or cut off, the default origin is the nearest line end and the result
  says so (`origin_offset_mm` and a warning) instead of calling it the corner. `se_features` edit of a circular
  pattern: going back to fewer instances kept the old spacing (6 → 8 → 6 left a 225 degree arc); the count is now
  written first when the spacing grows, the result is read back and a layout Solid Edge refuses is undone with an
  error. `se_relations` add: a relation between two fixed occurrences or two members of a rigid set, which Solid
  Edge calls solved without solving it, is refused and removed. `se_physical_properties` of an assembly: the
  moments of inertia about the origin were under the wrong names (Solid Edge returns Ixx, Ixy, Ixz, Iyy, Iyz,
  Izz). `se_screenshot` of a draft with `sheet`: showed the active sheet whatever was asked for; and
  `se_document` export of a PDF now holds a page per sheet (also for a draft in the background) and returns
  `pages`. `se_drawing_view` update: views of a model changed and saved in the same session were skipped because
  Solid Edge still flags them up to date; update now refreshes every view and returns the ones that `changed`.
  Tests: `tests/test_drawing_extras.py`, `tests/test_part_extras.py`, `tests/test_assembly.py`,
  `tests/test_physical.py`, `tests/test_draft.py`.
- [x] **v0.14.3 Evaluation fixes, batch 2 (side effects and model data)** — reading a saved document leaves it
  unchanged. `se_document` export to .png / .jpg / .bmp / .tif wrote a Solid Edge file under that name and marked
  the document changed; it now writes a real picture through the screenshot renderer (drafts too).
  `se_physical_properties` of an assembly reads stored values that are up to date instead of updating every time
  (the update marks the assembly changed), and says so when it had to update. `se_screenshot` fits a saved model
  by setting the camera (`View.Fit()` marks it changed) and pictures a document in the background from its own
  window, enlarged for the capture, without bringing it to the front (activation marks an open draft changed).
  Solid Edge's Save As PDF marks the active draft changed and draft pictures come from a PDF: the result has a
  note. `se_hole`: a through tapped hole is threaded all the way (it got a 2 mm thread, callout "M6 - 2 DEEP").
  `se_features` edit: a change that leaves a feature with a warning (pattern instances off the body) is undone
  and explained. `se_variables` set: lengths and angles inside a formula ("30 mm + margin") are converted to
  plain numbers in the document's units, which is all Solid Edge takes there; a refused formula is explained.
  Tests: `tests/test_clean_reads.py` (new), `tests/test_physical.py`, `tests/test_drawing_extras.py`,
  `tests/test_part_extras.py`, `tests/test_sketch_dims.py`.
- [x] **v0.14.4 Evaluation fixes, batch 3 (drawing layout)** — `se_dimension`: horizontal and vertical
  dimensions of every kind (`overall`, `distance`, `length`) land `offset` mm outside the view on the side asked
  for; the height of `overall`, vertical distances and line lengths used to end up on the other side or inside
  the view. The dimension line is read from the dimension's key points, because the sign and the origin of
  `TrackDistance` depend on the directions of the lines. A line's own length goes to the side of the view it is
  nearer to. `se_drawing_view` add: a base view without `position` goes into free space (clear of views,
  dimensions, tables, title block and revision block) instead of the sheet centre; the first view of a sheet
  without `scale` gets 1:1 or the largest standard scale that fits; warnings for no room (with a scale that would
  fit), an overlap, and a view that runs off the sheet (also from `edit`). `se_parts_list`: balloons were never
  moved (Solid Edge ties them to an alignment shape around the view, on which `Balloon.Move` does nothing) and
  sat on the parts list and the title block; they are now tied to a new alignment shape with a vertex at every
  free spot around the view, and the result warns when some found no place. A new parts list is put into
  assembly order at once, so later edits of columns or numbering keep rows and item numbers. A balloon's
  `range_mm` is its circle, `points_at_mm` the end of its leader. Test: `tests/test_drawing_layout.py` (new).
- [x] **v0.14.5 Evaluation fixes, batch 4 (read-outs that disagree)** — bounding boxes are exact on bodies with
  spline faces (`Body.GetExactRange`; a 19 mm helix was reported 21.9 mm wide). One name for one thing: `volume_m3` and
  `volume_mm3` wherever a body is reported, `range_min_mm` / `range_max_mm` / `size_mm` in `se_part_geometry`,
  `position_mm` / `rotation_deg` in `se_occurrences` list (the SI values are now `position_m` / `rotation_rad`),
  `center_of_mass` and `principal_moments_about_com_kg_m2` for parts as for assemblies, `folder` in
  `se_document_info` (was `path`), variable kinds "variable" / "dimension". `se_document_info`: features counted
  without the reference planes, only the working sheets of a draft. `se_relations` list names the occurrences of
  ground, rigid-set and centre-plane relations and a gear's ratio. `se_features` info on a hole: kind, counterbore
  / countersink / drill point / thread, the variables named after the feature, no names `se_variables` does not
  know, and only the edits that apply (also for patterns). `se_drawing_info`: item balloons, callouts and
  hole-table tags counted apart; a section view's model size without its caption. Section views: one added
  without `section_direction` could show the wrong side of the cut until the next forced update (the cutting side
  was switched after the view was made); it is now updated at once, and its orientation is read from the cutting
  plane's arrows. A folded view's result says which side of the model it shows. Tests: `tests/test_readouts.py`
  (new), `tests/test_assembly_extras.py`, `tests/test_assembly.py`, `tests/test_physical.py`.
- [x] **v0.14.6 Evaluation fixes, batch 5 (messages, descriptions, response size)** — `se_status` with
  `selection` and no document open returns an empty selection. `se_inspect`: `Documents.Item("name")` finds an
  open document by name, and an error names the step that failed and the object the path had reached.
  `se_run_python`: `result` comes back as JSON (dicts were a repr string), and an exception in the code is a tool
  error with the script's own traceback. Messages: a face selector like `face:+x` that matches nothing says to
  use a face id and names the planar faces leaning that way; tools that switch on `kind` say "kind 'sweep' needs
  path"; `se_features` rollback returns `rolled_forward`; `se_mirror` names its `mirror_plane`; a second parts
  list on a view has a note (no new balloons; the existing ones follow the list added or renumbered last).
  `se_edges`: new filter `edge_radius` (both end rims of a shaft in one feature). Descriptions and `se_help`:
  plane normals with an example, the sign of an align offset, the default end of `se_sync_edit` set_dimension
  (measure). Response size: `se_physical_properties` `limit` for `list_materials` with the closest names first;
  `se_api` describe of one enum value gives its nearest values, not the whole enum; `se_drawing_view` edit
  returns the edited view (`view`, was every view of the sheet as `views`) and `also_changed` for the views
  that moved or were rescaled with it. Tests: `tests/test_messages.py` (new), `tests/test_draft.py`,
  `tests/test_drawing_extras.py`, `tests/test_modeling.py`.

## Next

### Open follow-ups (blocked by the API, revisit with a newer Solid Edge)
- [ ] Relations moving a part inside a subassembly: `Occurrence.Adjustable = True` reads back False (property
  put, raw put alike) and there is no other API to make a subassembly adjustable; a relation to a nested part moves
  it but dirties the subassembly file.
- [ ] Cam relations: `AddPlanarCam` solves, but always puts the follower on the material side of the cam faces
  (inside a solid cam, inside the material of a groove cam) with no flip; a single cam face made Solid Edge throw.
- [ ] Assembly patterns with "fit" spacing (errors, or crashes Solid Edge on the left side) and along splines.
- [ ] Hole callouts for inch threads (untested: no inch thread tables used yet).
- [ ] External (cosmetic) threads on cylinders: `Threads.Add` / `AddEx` return E_INVALIDARG for every argument
  form tried (lists, typed VARIANT arrays, raw Invoke, nested arrays, edges as ends, HoleData types 33/37,
  ThreadSetting 164, ThreadDiameterOption); a 2003 Eng-Tips thread reports the same. Threaded holes work.
- [ ] New 3D (PMI) dimensions in synchronous parts: `PMI.Dimensions.Add*` return None and add nothing, so only the
  dimensions that come from consumed sketches can drive faces.
- [ ] Thin-wall extrudes in synchronous mode: `AddWithThinWall` crashed Solid Edge (refused by the tool). Open
  thin-wall profiles gave inconsistent volumes in ordered mode and fail as a base feature (not offered).
- [ ] Synchronous radius changes on a hole feature's face: Solid Edge refuses them ("cannot be made, change the
  Design Intent settings"); plain cut cylinders work. `FaceOffsets` / `FaceMoves` / `DeleteHoles` had no effect.

### Later
- [ ] Physical properties relative to a coordinate system; user-defined (overridden) mass properties.
- [ ] Event sinks for change notifications.
- [ ] Hardening on real user files, beyond the training files: very large assemblies, families of parts,
  broken references, read-only/managed files, the modelling tools on existing parts.
- [ ] Synchronous follow-ups: live rules / design intent options, steering wheel moves along an edge, sync
  sketches (2D sketches that stay editable), editing helix parameters (not readable through the API).

### Not planned
- Sheet metal (tab, flange, bend, flat pattern + DXF): not used (decided 2026-12-05).

## Known limitations

- Synchronous parts: only the 3D dimensions from consumed sketches exist (named shapes keep their names, others
  become Linear_3, Circle_Diameter_1, ...); positions to base planes are not drivable; face moves follow Solid
  Edge's default live rules. Thin-wall extrudes are ordered-only.
- Sketch redraws (`edit_sketch`): extrudes and extruded cuts whose sketch is one profile (Solid Edge splits
  disjoint or overlapping loops into several profiles); a restored sketch loses its dimensions. Pattern edits:
  rectangular and circular patterns made in ordered mode.
- Sketch dimensions: polygons, regular polygons, paths and hole positions are not dimensioned (only kept
  horizontal/vertical); on inclined faces shapes are sized but fixed in place (no base plane to measure from).
  Feature extents keep Solid Edge's own variable names (`ExtrudedProtrusion_1_FiniteDepth`).
- Face sketches: an unused reference plane on a face that survives a recompute "poisons" that face (later planes
  on it come out degenerate). The tools never leave one behind, but a user's own unused face plane can; the error
  then suggests a base plane + offset.
- `se_pattern` / `se_mirror` can't copy a hole made from several positions (Solid Edge merges the extra positions
  into the hole as a user-defined pattern). Patterns on inclined faces are not supported.
- Offscreen model screenshots (Solid Edge minimized) are flat-shaded, without materials, colours from the file or
  reference geometry; curved faces are as fine as the STL export. Assemblies render up to 300 parts. Past
  ~1500 exact edges the rest come from the mesh (creases), and big assemblies take ~10 s (JigSaw: 26 parts,
  72k triangles, 11.5 s).
- Holes: no inch thread tables tested, no from-to / through-next extents.
- Feature edits: a round larger than its faces can come out igFeatureOK with odd geometry (Solid Edge doesn't
  flag it), so check the returned volume/bounding box. Hole edits change finite depths only. Loft/sweep sections
  take one closed shape each, and a section's first vertex is its loft start point.
- Drawings: section views are always placed in line with the parent (sideways moves drag the parent); when no
  aligned spot is free the tool says so instead of breaking alignment. Parts lists don't report their sheet
  (assumed to be the active one); columns can be hidden but not added. Hole callouts can't be moved afterwards
  (re-create them). Broken-out sections take straight-edged profiles only. Detail views are independent (a
  dependent detail view exposes no geometry to dimension). Centre marks/lines can be added but not listed or
  deleted individually.
- Physical properties: a part without a material counts with a near-zero default density in assembly totals
  (reported as a warning). Distances to reference planes are approximate (~0.0001 mm). A whole subassembly is
  measured part by part (Solid Edge refuses subassembly occurrences in MinimumDistance), up to 200 parts.
- Interference: the volume and centre per pair come from parsing Solid Edge's text report (English UI, display
  precision); without them the pairs are still returned. Parts inside subassemblies are reported by the path
  given (Solid Edge returns them without names).
- Relations into subassemblies: occurrence2's top-level occurrence moves as a whole; parts inside a subassembly
  can't be repositioned from the top level. Angle relations always measure counter-clockwise about the measure
  plane (`flip` reverses).
- Assembly patterns: no rectangular/circular patterns of occurrences without a part feature pattern (the API has
  none); the copies follow the pattern associatively. Along a curve: lines and arcs with fixed spacing only.
- Rigid sets take top-level occurrences; gear relations need the two cylinders already constrained (e.g. axial).
- Never run makepy/gencache for Solid Edge type libraries on this machine (it changes COM call behaviour); the
  server forces late binding regardless.

## Review gaps (2026-12-04, after v0.5)

Gaps found in a review of v0.1–v0.5. These are about using the server on real work, not about missing tools.

1. ~~**Only tested on geometry it built itself.**~~ Read-only tools now tested on the Siemens training files
   (v0.6.3); still open: the user's own files, families of parts, broken references, managed files.
   Originally: every test built its own simple part. Real files (families of
   parts, broken references, large assemblies, managed/read-only files) are untested. Move the "Hardening on real
   user files" item earlier: run the read-only tools against a few real files first.
2. **Ordered modelling only.** Users who model mostly in synchronous mode can't use the modelling tools on their
   parts. Priority depends on how the user models.
3. ~~**Sketches have no dimensions or constraints.**~~ Done in v0.6.2 for rectangles, circles and slots. Profiles are only joined at their corners, so parts can't be
   changed by editing a sketch dimension later; only feature extents are editable. Add driving dimensions (and
   optionally links to variables) to generated sketches.
4. **Features start only on base or offset planes.** Most real parts need features on existing faces (v0.6).
5. ~~**Weak visual feedback.**~~ Done in v0.6.1: screenshots work while Solid Edge is minimized.
6. ~~**Tool count is growing.**~~ Done in v0.12: 56 tools merged into 33 action tools, tool sets via
   `SE_MCP_TOOLSETS`, compact schemas (79.9k -> 49.8k characters advertised). Keep adding new operations as
   actions of existing tools where they fit, and lean on `se_api` + `se_run_python` for the long tail.
7. ~~**No single test run.**~~ Done: `tests/run_all.py` runs every live suite (own process, logs, summary, leftover
   check). Originally: the tests are separate live scripts that need Solid Edge running. Add one command that
   runs all of them, to catch regressions as the server grows.

Suggested order: ~~sketching on faces (v0.6)~~ → ~~a screenshot that works while minimized (v0.6.1)~~ → ~~sketch dimensions and
constraints (v0.6.2)~~ → ~~read-only tests against real files (v0.6.3)~~ → ~~drawing content (v0.7)~~ → ~~assemblies continued (v0.8)~~ → ~~physical properties and measuring (v0.9)~~ → ~~drawing/assembly follow-ups (v0.10, v0.11)~~.
