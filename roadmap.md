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

## Next

### v0.6 Sketching on faces
- [ ] Sketch planes from model faces (`RefPlanes.AddParallelByDistance` on a face, or face as profile plane), so
  features can start on existing geometry instead of only base/offset planes.
- [ ] Pick faces by normal / position (reuse `se_list_faces` logic for parts).

### v0.7 Drawing content
- [ ] Section views (cutting plane on a parent view).
- [ ] Parts lists and balloons for assembly drawings.
- [ ] Title-block / file properties (title, drawing number, author) via document properties.
- [ ] Centre marks / centre lines (`RetrieveCenterLinesCenterMarks`).
- [ ] Dimensions on detail views (DV geometry collections come back empty; investigate).

### v0.8 Assemblies, continued
- [ ] Interference check (`CheckInterference` fails from pywin32 with a type mismatch; try other variant layouts or
  `AnalyzeInterference`-style APIs).
- [ ] Angle and tangent relations.
- [ ] Faces of occurrences inside subassemblies.
- [ ] Patterns of occurrences.

### Later
- [ ] Sheet metal (tab, flange, bend, flat pattern + DXF).
- [ ] Synchronous modelling support (currently ordered mode only).
- [ ] Physical properties (mass, centre of gravity) with material assignment.
- [ ] Event sinks for change notifications.
- [ ] Hardening on real user files (large assemblies, families of parts, read-only/managed files).

## Known limitations

- Ordered part modelling only; sketches only on base reference planes and planes offset from them.
- Part/assembly screenshots come out tiny (window size) while Solid Edge is minimized; `View.SaveAsImage` with an
  explicit width/height renders only the triad. Draft screenshots are fine (PDF route). Possible fix: render an
  exported image or STL ourselves, or temporarily restore the window if the user agrees.
- Holes: no inch thread tables tested, no hole callouts on drawings yet, no from-to / through-next extents.
- `CheckInterference` unusable from pywin32.
- Never run makepy/gencache for Solid Edge type libraries on this machine (it changes COM call behaviour); the
  server forces late binding regardless.
