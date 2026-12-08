# Full evaluation of the Solid Edge MCP server: the "EVAL-100 gear stand"

This file is a prompt. Give it to an agent that has the `solid-edge` MCP server connected (all tool sets) and a
shell, with Solid Edge running:

> Run the evaluation in `evals/full-eval.md` and write the report it asks for.

It is not a replacement for `tests/run_all.py`. The test suites replay fixed calls and check fixed answers. This
evaluation has an agent design a small product end to end (9 parts, a subassembly, an assembly, two drawings)
from a specification, working only from the tool descriptions and `se_help`, the way a real user's agent would.
It looks for wrong results, tools that disagree with each other, errors that leave things half done, misleading
messages, and places where the descriptions were not enough.

Expected numbers come from `evals/expected_values.py` (analytic, no Solid Edge needed). Keep the two files in
step.

---

## 1. Your job

You are evaluating the server, not trying to finish the model at any cost. Build what section 4 specifies, check
every checkpoint, exercise every tool and action in the coverage matrix (section 6), and write the report
(section 7). A failed step that is recorded precisely is a good result. A failed step that you quietly worked
around is a lost finding.

Expect roughly 300 to 400 tool calls and 40 minutes to two hours.

## 2. Rules

**Safety**

1. Call `se_status` first. Write down every open document (name, path, dirty flag). These belong to the user or
   to another agent: never modify, save, activate-and-edit or close them. At the end, check they are all still
   open with the same dirty flags.
2. Create a fresh working folder with the shell: `%TEMP%\se_mcp_eval\<YYYYMMDD-HHMMSS>` (called `W` below). Save
   and export only into `W`. Never write over an existing file except where a step says so.
3. Pass `document` on every call that takes it. Another agent or the user may be working in the same Solid Edge
   session, so the active document can change under you. In `se_run_python`, find your document by iterating
   `app.Documents` and comparing names; do not rely on `doc`. `se_inspect` has no `document` argument: start
   its path at `Documents.Item("<name>")`, not at `ActiveDocument`.
4. Close only documents you created, each by its exact name. Never start or stop Solid Edge. Never run
   makepy / gencache.
5. No sheet metal: it is out of scope for this project.
6. If a call hangs for more than two minutes or Solid Edge shows a dialog, stop, record it as a finding (S1) and
   tell the user; a dialog may need a human click.

**Black box**

7. Work from the tool descriptions, the server instructions, `se_help` and `se_api`. Do not read `src/` or
   `tests/` to find out how to call a tool. If you could not work out a call without the source, that is a
   finding (category DOCS). Two exceptions: read `src/solid_edge_mcp/__init__.py` for the version, and run
   `git rev-parse --short HEAD` and `git status --short` for the report header.
8. Do not change the server during a run, and do not fix what you find.

**Recording**

9. For every checkpoint record PASS, FAIL, BLOCKED (an earlier failure made it impossible) or SKIPPED (with the
   reason). Compare numbers with these tolerances unless a step gives its own: volumes 0.05 mm3, lengths and
   positions 0.001 mm, masses 1e-6 kg, angles 0.001 degrees.
10. When a call fails or returns something wrong: record the exact arguments and the response first. Retry at
    most twice with corrected arguments (record why each retry was needed). If the tool still cannot do it, use
    the fallback the step names, or `se_run_python`, so that later stages can go on, and mark the step
    WORKAROUND.
11. Before reporting a wrong number as a server bug, check the specification: recompute the expected value from
    the geometry. If the specification is wrong, report it under EVAL-SPEC, not as a bug.
12. Append each stage's results to the report file as soon as the stage ends, so that a crash or a timeout does
    not lose them.
13. Note every call that takes more than 30 seconds, and every response longer than about 20,000 characters.

## 3. Invariants

Check these throughout, not only where a step names them. Any violation is a finding.

- **I1 One volume.** After every feature, the volume and bounding box the feature tool returned equal
  `se_part_geometry`. At each part's end they also equal `se_physical_properties` and `se_document_info`.
- **I2 Mass.** mass = density x volume for every part; an assembly's mass = the sum of its parts' masses.
- **I3 Feature tree.** Every feature a tool reports exists in `se_features` action `list` under that name with
  an OK status. A failed or refused call adds no feature, sketch or reference plane.
- **I4 Atomic failure.** After every refused or failed call the volume, the feature count and (in assemblies)
  the occurrence and relation counts are unchanged.
- **I5 Round trips.** Suppress then unsuppress, edit then edit back, rollback then roll forward, move then move
  back, save / close / open: each returns exactly the earlier state.
- **I6 Units.** The same query in `mm` and in `in` differs by the factor 25.4 and nothing else. SI fields
  (`*_m`, `*_m3`) agree with the display fields.
- **I7 Names.** A name a tool returns (feature, occurrence, view, variable, relation index) is accepted as given
  by every other tool.
- **I8 Descriptions.** What a tool does matches its description and `se_help`. Field names for the same thing
  are the same across tools (note differences such as `volume_m3` here and `volume_mm3` there).
- **I9 Errors.** An error message names the cause and what to do instead. No raw COM error without context, no
  silent success that did nothing.
- **I10 Clean hands.** No documents, files, sketches or planes are left behind except those the specification
  asks for.

## 4. The product

A bench-top gear stand. All lengths are millimetres. Checkpoint values marked `=` are exact (analytic);
`about` values have the tolerance given.

Final layout, in assembly coordinates (base plate lower-left-bottom corner at the origin):

```
base      plate x 0..200, y 0..120, z 0..15
bracket 1 foot x 20..80, y 40..80, on the plate; wall x 20..28; bore axis along X at y = 60, z = 55
bracket 2 the same part turned 180 degrees about Z: wall x 172..180, foot x 120..180, y 40..80
bushing   one in each bore: x 20..30 and x 170..180
shaft     axis along X at y = 60, z = 55, from x = 10 to x = 190; collar x 30..42
gear      on the shaft against the collar: disk x 42..52, hub x 52..60
cover     on the plate: x 60..140, y 88..116, z 15..40 (plus a boss and a handle on top)
pins      one in each of the four counterbored holes, heads below the plate surface
spring    standing on the plate at (100, 20)
clamp     lying on the plate, centred over (150, 20)
```

### Stage 0. Session and reference tools

- 0.1 `se_status`, then again with `selection: true`. Record the Solid Edge version and the open documents.
  Call `selection: true` once more later, while one of your documents is open (with no document open it must
  return an empty selection, not an error).
- 0.2 `se_help` for all six topics. Read them: you will be held to them (I8). Note anything in them that is
  wrong or missing as you go.
- 0.3 `se_api` action `search` for the call that makes a finite extruded protrusion, then `describe` it and one
  enum value from its signature. Checkpoint: the description gives a signature and the enum's values.
- 0.4 `se_physical_properties` with `list_materials` for "6061", "Steel", "bronze" and "ABS". Record the names
  you will use below. If there is no bronze or ABS, use a density instead (8800 and 1050 kg/m3).

### Stage 1. Part A, `base.par` (ordered)

Build in this order on a new ordered part. Sketch coordinates are [x, y] on the top plane.

| Step | Feature | Checkpoint (volume after the step) |
|---|---|---|
| A1 | Extrude a rectangle named `base`, corner [0, 0], 200 x 120, height 15 | = 360000.000; box [0,0,0]..[200,120,15]; variables `base_width`, `base_height` exist |
| A2 | Round R10 on the four vertical edges, chosen with a filter, not by id | = 358712.389 |
| A3 | Counterbored hole on the top face at [20, 20]: d9 through, counterbore d15 x 8 deep | removes 1859.037 |
| A4 | Rectangular pattern of A3: 2 x 2, spacing 160 x 80 | = 351276.239 |
| A5 | Threaded M6 hole through, on the top face at [100, 35] | removes pi/4 x tap^2 x 15, with the tap drill the tool reports |
| A6 | Mirror A5 about the plane y = 60 | removes the same again; a circular edge is centred at (100, 85) |
| A7 | Countersunk hole on the top face at [100, 60]: d5.5 through, countersink d11 x 90 degrees | removes 443.488 |
| A8 | Blind hole on the top face at [60, 60]: d8, 10 deep, 118 degree drill point | removes 542.925 |
| A9 | Slot cut through all on the top face, named `slot`: start [140, 60], end [170, 60], width 10 | removes 5678.097; `slot_length` = 30, `slot_width` = 10 |

With the 4.917 mm tap drill `se_hole` reports for M6, the volume after A9 is 344042.074. Call the measured
value **V_A**. The tree has 9 features, all OK.

- A10 Reads. `se_features` list; `se_features` info on A1, A3, A4 and A9; `se_edges` list (all, then
  `geometry: "circle"`, then `within_box` around one counterbore); `se_list_faces` (all, then by `normal`
  [0, 0, 1], then `geometry: "cylinder"` with `radius` 7.5: expect 4); `se_part_geometry`; `se_document_info`.
  Checkpoint: I1, and the face and edge filters return what the geometry says.
- A11 Edits. After each line the state must be exactly as stated; the lines marked "back" must return V_A (I5).
  - a. Edit A1's height to 20: adds 116097.076 (with the 4.917 tap drill; the through holes and the slot get
    deeper, the counterbores, countersink and blind hole do not). Back to 15.
  - b. Suppress the slot: adds 5678.097. Unsuppress: back. Rename the slot feature to `SlotCut`; every later
    call uses the new name.
  - c. Roll back to the round (A2). `se_part_geometry` now shows 358712.389. Cut a pocket named `pocket` on the
    top face: rectangle corner [30, 50], 20 x 10, 5 deep. Roll forward. The pocket is third in the tree and the
    volume is V_A - 1000.
  - d. Reorder the pocket to after `SlotCut`: same volume, new order in `se_features` list.
  - e. `edit_sketch` on the pocket: a circle of radius 5 at [40, 55]. Volume V_A - 392.699.
  - f. Delete the pocket: back.
  - g. Edit the pattern A4 to 3 x 2 with spacing 80 x 80: removes 3718.075 more. Then ask for 4 x 2 with
    spacing 80 (the fourth column would be off the plate): expect a refusal and no change (I4); if it is
    accepted, record what the tool did. Then 2 x 2 with spacing 160 x 80: back.
  - h. `se_variables` list. Set `slot_length` to "35 mm": removes 750 more. Back to "30 mm".
  - i. Set `base_width` to "210 mm": adds 18000; the box reaches x = 210 and the holes do not move. Back to
    "200 mm". Create a user variable `margin` = "20 mm". Set `base_height` to the formula "100 mm + margin":
    volume unchanged. Set `margin` to "30 mm": adds 30000. Set `margin` back to "20 mm": back.
- A12 Errors (each must be refused, explain itself, and leave V_A and 9 features: I4, I9):
  a cut whose sketch is off the plate ([300, 300]); a hole at [300, 300]; `se_features` info on a feature that
  does not exist; `se_features` action `info` without a name; a counterbore without its sizes; `se_edges`
  round with a `within_box` that contains no edge; `se_edges` chamfer with no setback.
- A13 Finish. Set the material to the 6061 aluminium: mass = reported density x V_A (I2). Repeat
  `se_physical_properties` with `units: "in"` (I6). Set properties Title "EVAL-100 base plate", Document Number
  "EVAL-101", Revision "A", and a custom property "Eval Run" = the run id. List the properties. Screenshot
  `iso` with renderer `window` and `top` with renderer `model`, both with `save_to` in `W`; look at them and say
  whether they show the part correctly. Save as `W\base.par`. `se_document_info`: not dirty, path set.
- A14 Persistence and lifecycle. Try to save `base.par` to the same path again as Save As without `overwrite`:
  refused. Make a harmless change (set the Revision to "B"), then `close` without flags: refused. Save in
  place, close, `open` it again: V_A, 9 features, the properties and the material are all still there (I5).
  Export to `.stp`, `.x_t`, `.stl` and `.png` in `W`; check with the shell that each file exists and is not
  empty. Checkpoint: `se_status` shows `base.par` not dirty (exports and reads leave a saved document
  unchanged; list the calls made since the save). Close it without flags.

### Stage 2. The other ordered parts

Save each as `W\<name>.par` and close it. Check I1 to I3 on each. Take one `model` screenshot of each and say
whether it looks right.

**B, `shaft.par`.** Sketch on the front plane, [x, z]. Axis [[0, 0], [180, 0]].

| Step | Feature | Checkpoint |
|---|---|---|
| B1 | Revolve the polygon [0,0] [180,0] [180,6] [32,6] [32,10] [20,10] [20,6] [0,6] through 360 degrees | = 22770.264; box x 0..180, y and z -10..10 |
| B2 | Revolve-cut a groove: rectangle named `groove`, corner [170, 5], 1.2 x 1, same axis | removes 41.469 |
| B3 | Chamfer 1 mm on the two end rims (the r6 circles at x = 0 and x = 180), chosen with filters. One call if you can (`edge_radius` 6 also matches the circles where the shaft meets the collar and the groove, so it needs another filter or ids); two calls are fine; record which | removes 35.605 in total |
| B4 | Helix cut: section rectangle centred [2.5, 5.75], 1 x 1, about the same axis, pitch 2, 3 turns | removes about 79.522 (tolerance 1.5) |

Final about 22613.668. Straight after B1, before B2: `se_features` edit the revolve angle to 270
(= 17077.698), then back to 360 (I5). Material Steel. Error checks: a helix with only `pitch`; a revolve whose
axis crosses the profile.

**C, `gear.par`.** Top plane.

| Step | Feature | Checkpoint |
|---|---|---|
| C1 | Extrude height 10: a circle named `disk`, diameter 60, at [0, 0], with a d12 circle inside it at [0, 0] | = 27143.361 (the inner circle is a hole) |
| C2 | Cut a d6 hole through all on the top face at [20, 0] | removes 282.743 |
| C3 | Circular pattern of C2: 6 about [0, 0] | = 25446.900 |
| C4 | Edit the pattern to 8 | = 24881.414; then back to 6 |
| C5 | On the top face, extrude height 8: a circle of radius 10 with a circle of radius 6 inside it | adds 1608.495 |

Final = 27055.396. Set `disk_diameter` to "64 mm" and back (I5). Density 7850: mass = 0.212385 kg.

**D, `bracket.par`.** Top plane [x, y]; front plane [x, z]; the -x face [y, z].

| Step | Feature | Checkpoint |
|---|---|---|
| D1 | Extrude a rectangle named `foot`, corner [0, 0], 60 x 40, height 8 | = 19200 |
| D2 | On the top face, extrude a rectangle corner [0, 0], 8 x 40, height 50 (the wall) | = 35200; box z max 58 |
| D3 | Rib, thickness 5, on the plane y = 20: path from [8, 20] to [20, 8] | adds 360 |
| D4 | Hole d16 through the wall, drilled from the -x face at [20, 40] | removes 1608.495; one cylinder face of radius 8 with its axis along X through y = 20, z = 40 |
| D5 | One hole feature with two positions, d6.6 through the foot, at [40, 10] and [40, 30]. The foot's top is not the outermost +z face, so find the right face or plane | removes 547.391 |

Final = 33404.113. Material Steel. Error checks: a rib on a plane outside the body; `se_pattern` of D5 (a
hole with several positions cannot be patterned: the message should say so).

**E, `cover.par`.** Top plane.

| Step | Feature | Checkpoint |
|---|---|---|
| E1 | Extrude a rectangle named `cover`, centre [0, 0], 80 x 28, height 25 | = 56000; box x -40..40, y -14..14 |
| E2 | Draft the +x face 5 degrees inward about the top plane (z = 0) | = 55234.474; the top face's +x edge is at x = 37.813 |
| E3 | Shell, wall 2, bottom face open | about 13842.069 (tolerance 5) |
| E4 | Loft on top: a 16 x 16 square centred [-20, 0] at z = 25 to a circle of radius 5 centred [-20, 0] at z = 37 | adds between 942.5 and 3072; box z max 37 (boxes are exact, also on spline faces: the 0.001 tolerance applies; record the reported value) |
| E5 | Sweep a handle: circle of radius 2 centred [5, 0] at z = 25, along a path on the front plane: [5, 25] up to [5, 35], arc to [10, 40] about [10, 35], line to [25, 40], arc to [30, 35] about [25, 35], line to [30, 25] | adds about 637.215 (tolerance 5); box z max 42 |

`se_features` info and edit: shell thickness to 3 and back, draft angle to 8 and back (I5). Material: the ABS
you found, or density 1050. Error checks: shell thickness 20; a loft with one section; a sweep without a path.
If E5 fails with the five-segment path, record it and retry with the first two segments only.

**F, `spring.par`.** Helix, base feature: section a circle of radius 1.5 centred [8, 2] on the front plane,
axis [[0, 0], [0, 10]], 5 turns over a height of 30, left-handed. Checkpoint: about 1776.529 (tolerance 1); the
tool reports pitch 6; box x and y -9.5..9.5, z 0.5..33.5 (exact). Density 7850.

**G, `pin.par`.** Model this one in centimetres (`units: "cm"`): extrude a circle of diameter 0.8 at [0, 0],
height 2.0; then, on a plane 2.0 above the top plane, a circle of diameter 1.3, height 0.7. Checkpoint:
= 1934.436 mm3; box z 0..27 mm (I6). Material Steel.

**H, `bushing.par`.** Thin-wall extrude: a circle of radius 8 at [0, 0], wall 2, height 10. Checkpoint:
= 879.646; one cylinder face of radius 8 and one of radius 6. If thin-wall refuses a circle, record it and use
two concentric circles instead. Material: the bronze you found, or density 8800.

### Stage 3. Part S, `clamp.par` (synchronous)

New part with `mode: "synchronous"`. `se_features` action `mode` confirms it.

| Step | Action | Checkpoint |
|---|---|---|
| S1 | Extrude a rectangle named `blk`, corner [0, 0], 40 x 20, height 10 | = 8000; the result lists 3D dimensions `blk_width`, `blk_height` |
| S2 | `se_sync_edit` dimensions; set `blk_width` to 30 and keep it locked | = 6000; locked; record which side moved and whether that matches the description of `move` |
| S3 | `se_variables` set `blk_height` to "24 mm"; then `se_sync_edit` set it back to 20 with `move: "symmetric"` | = 7200, then = 6000 |
| S4 | Move the +z face by 5; then by -5 | = 9000, then = 6000 |
| S5 | Cut a circle of radius 4 through all at the middle of the top face; grow its face by 1 (`radius`); delete that face | removes 502.655; then 785.398 in total; then = 6000 |
| S6 | Round R3 on the four vertical edges; delete the four round faces | removes 77.257; then = 6000 |
| S7 | Rotate the +x face by 10 degrees about its own bottom edge; rotate it back (the face no longer points along +x: pick it by its id; record whether the error for `face:+x` told you so) | changes by 176.327 either way; then = 6000 |
| S8 | `se_hole` d5 through at the middle of the top face | removes 196.350 |
| S9 | Switch to ordered mode; extrude a 10 x 10 boss, height 2, on the top face, its corner 2 mm in from the box's minimum x and y corner; edit its height to 3 and back | adds 200; `se_features` mode counts 1 ordered feature |

Final = 6003.650. Guards (each refused with a message that says what to use instead): `se_features` edit on
S1; `se_features` rollback to S1; a thin-wall extrude while in synchronous mode (try it before S9);
`se_sync_edit` move while in ordered mode (after S9); `se_sync_edit` set_dimension on a name that does not
exist. Density 2700. Record the final
bounding box (you need it to place the clamp). Save as `W\clamp.par` and close.

### Stage 4. Subassembly, `drive.asm`

New assembly. Place `shaft.par` (first, so grounded) and `gear.par`. Relations: axial, the gear's bore to a
shaft cylinder of radius 6; mate, the gear's flat back face (the face of its d60 disk away from the hub) to the
collar's face at shaft x = 32. Checkpoints: both relations solved; the gear's origin is at (32, 0, 0) with its
axis along +X; `se_check_interference` finds none; `se_measure` shaft to gear = 0. Save as `W\drive.asm`, close.

### Stage 5. Assembly, `rig.asm`

New assembly. Do the steps in order; several depend on holes still being empty.

- 5.1 Place `base.par` (grounded at the origin). `se_occurrences` list.
- 5.2 Bracket 1 by relations. Place `bracket.par` loose near (20, 40, 60). Mate its bottom to the base's top
  face. Align its -x face with the base's -x face, 20 mm in. Align its -y face with the base's -y face, 40 mm
  in. Checkpoint: origin (20, 40, 15), no rotation; three relations solved. Record how many attempts the offset
  signs and `flip` took, and whether the description let you predict them.
- 5.3 Bracket 2 by coordinates. Place `bracket.par` at (180, 80, 15) with rotation [0, 0, 180] and ground it.
  Checkpoint with `se_list_faces` on the occurrence: the radius-8 cylinder's axis runs along X through y = 60,
  z = 55. `se_measure` between the two walls' inner faces = 144.
- 5.4 Move tests on bracket 2: `move` with `translate` [0, 0, 10] and back; ground false and true. Back at
  (180, 80, 15), grounded (I5).
- 5.5 Bushing 1. Place `bushing.par`. Axial to bracket 1's bore; align its end face with bracket 1's outer
  (-x) wall face so that it lies flush there and sticks out 2 mm on the inner side. Checkpoint: the bushing's
  axis is along X through y = 60, z = 55, and it spans x 20..30.
- 5.6 Bushing 2 with an assembly pattern, kind `duplicate`: copy bushing 1, as positioned on bracket 1, onto
  bracket 2. Checkpoint: one new occurrence, spanning x 170..180 on the same axis. `se_assembly_pattern` list.
- 5.7 Drive. Place `drive.asm`. Axial: bushing 1's inner cylinder to a radius-6 shaft cylinder, addressed by
  path (`drive.asm:1/shaft.par:1`). Mate: bushing 1's inner end face (at x = 30) to the collar face at shaft
  x = 20. Checkpoint: the subassembly's origin is (10, 60, 55); the relation lists the top-level occurrence;
  `se_list_faces` with the path `drive.asm:1/gear.par:1` puts the disk between x = 42 and x = 52;
  `se_measure` gear (by path) to base = 10, and gear to bracket 1 = 2.
- 5.8 Cover. Place `cover.par`. Mate its bottom rim to the base's top face. `center_plane`: the cover's own
  right reference plane centred between the base's -x and +x faces. Align its +y face with the base's +y face,
  4 mm in. Checkpoint: origin (100, 102, 15); `se_measure` between those two +y faces = 4.
- 5.9 Pin 1. Place `pin.par`. Axial to the counterbored hole at (20, 20); mate the underside of its head to
  the counterbore's floor. Checkpoint: origin (20, 20, -13).
- 5.10 Gear relation (temporary). Place a second pin; axial to the hole at (180, 20). Add a `gear` relation
  between the two pins' shanks with `gear_teeth` [20, 40]. Checkpoint: solved and listed as a gear. Also check
  that giving `gear_ratio` and `gear_teeth` together is refused. Then delete the second pin: its relations go
  with it (count them before and after).
- 5.11 Pins 2 to 4 with an assembly pattern, kind `feature`: pin 1 along the base's hole pattern.
  Checkpoint: 3 new occurrences at (180, 20, -13), (20, 100, -13), (180, 100, -13).
- 5.12 Interference found. Place a spare pin at (40, 100, 0), grounded. `se_check_interference` on the whole
  assembly: exactly one pair (the spare pin and the base), volume = 753.982, centre (40, 100, 7.5). Repeat with
  `occurrences` = the spare pin and `against` = a list naming the base; with `against: "itself"` on the four
  good pins (none); and with the path `drive.asm:1/gear.par:1` against `"others"` (none).
- 5.13 Tangent (temporary). Add a `tangent` relation between the base's top face and the spare pin's shank,
  offset 2. Checkpoint: the shank's axis is horizontal at z = 21. Delete the relation by index, then delete the
  spare pin.
- 5.14 Angle (temporary). Place a second `clamp.par` near (300, 20, 15). Mate its bottom to the base's top
  face. Add an `angle` relation of 30 degrees between the base's front reference plane and the clamp's -y
  face. Checkpoint: it is turned 30 degrees about Z (either sense; `flip` gives the other); record the measure
  element the tool chose. Delete this occurrence.
- 5.15 Spring and clamp. Place `spring.par` at (100, 20, 40) and `clamp.par` so that its bounding-box centre is
  over (150, 20), with its bottom at z = 40 (with the stage 3 box x 0..30, y 2..22 this is position
  (135, 8, 40); recompute it from the box you recorded); neither grounded. `rigid_set` of the two. Mate the clamp's bottom
  to the base's top face. Checkpoint: both dropped by 25 (spring origin z = 15); the rigid set is listed and
  solved.
- 5.16 Curve pattern (temporary). `se_assembly_pattern` kind `along_curve`: the spring, 3 positions 25 apart
  along the straight line [100, 20] to [40, 20] on the top plane offset 15. Checkpoint: new occurrences at
  (75, 20, 15) and (50, 20, 15). Delete the pattern: the copies and the sketch and plane made for it go too.
- 5.17 Errors (I4, I9): a relation to an occurrence that does not exist; a mate between two faces of the same
  occurrence; a tangent between two planar faces; a mate that cannot be solved (bracket 2's top face to the
  base's top face with `unground_second: false`): it must be removed again and reported; `se_occurrences` place
  of a file that does not exist; `se_measure` with an unknown occurrence.
- 5.18 Final state. `se_occurrences` list: 13 top-level occurrences (base 1, bracket 2, bushing 2, drive 1,
  cover 1, pin 4, spring 1, clamp 1). `se_relations` list: every relation solved; filter by one occurrence.
  `se_check_interference`: none. `se_physical_properties`: mass = the sum of the parts' masses times their
  counts, no parts without density (I2). `se_document_info`. Screenshots: `iso` with both renderers, and
  `front`; say whether every part is visible and in the right place. Save as `W\rig.asm`. Export `.stp`.
  Close, open again: same occurrences, relations all solved, same mass (I5). Leave it open: stage 8 uses it.

### Stage 6. Drawing 1, the base plate (`se_create_drawing`)

- 6.1 `se_create_drawing` of `W\base.par`: views front, top, right, iso; sheet A2 (A3 has no room in line with
  the top view for the section views of 6.7); scale chosen by the tool; no centre lines. Checkpoint: four views, all on the sheet, none overlapping; an ISO scale; the top view's model
  size is 200 x 120 and the front view's 200 x 15. `se_drawing_info`.
- 6.2 `se_list_view_geometry` on the top view (all, then circles only). Checkpoint: four circles of diameter
  15, four of 9, one of 11, one of 5.5, one of 8, plus the M6 holes' circles; the corner arcs have radius 10.
  Work out sheet positions for the steps below from this geometry, not from assumptions about padding.
- 6.3 Dimensions on the top view, each checked against the model: `overall` (200 and 120); `distance` between
  two counterbore centres, horizontal (160) and vertical (80); `diameter` of a counterbore (15); `radius` of a
  corner (10); `length` of the straight part of the bottom edge (180). On the front view: `length` of a
  vertical edge (15). Stack two dimensions on the same side with different offsets. Checkpoint: values exact,
  and no dimension text overlaps a view or another dimension (use the boxes in `se_drawing_info`).
- 6.4 `hole_callout` for every hole in the top view. Checkpoint: 8 callouts; the counterbore ones mention 15 and
  8, the countersink 11, the threaded ones M6, the blind one 8 and 10. A callout on a slot arc or a line
  is refused.
- 6.5 `center_mark` on two chosen circles; `centerlines` on the front view; `model` dimensions on the right
  view. Record the counts. Delete one dimension by index: the count in `se_drawing_info` drops by one.
- 6.6 `se_hole_table` on the top view. Checkpoint: 8 rows; X/Y from the lower-left corner are (20, 20),
  (180, 20), (20, 100), (180, 100), (100, 35), (100, 85), (100, 60), (60, 60). A second table for only the four
  counterbores with the origin at the hole at (20, 20): X/Y (0, 0), (160, 0), (0, 80), (160, 80). Delete the
  second table.
- 6.7 Section views from the top view:
  - A-A, straight, along y = 60 (through the blind hole, the countersink and the slot). Checkpoint: caption
    "SECTION A-A", placed in line with the parent, its cutting line listed on the top view.
  - B-B, stepped: along y = 100 from the left of the plate to x = 60, down to y = 85, then on to the right of
    the plate (through a counterbore, then the mirrored M6 hole).
  - Two views of one bent line, from the corner region through the counterbore at (20, 20) along y = x to
    (60, 60), then along y = 60 to the right of the plate: once `standard`, once `aligned`. Checkpoint: the
    aligned view is between 18 and 30 wider (model units) than the standard one. Delete both.
  - A vertical cut along x = 100 with `section_direction: "left"` and `section_only: true`.
  - Delete B-B: its cutting line goes with it.
  - Errors: a cutting line that misses the view; a direction along the cutting line.
- 6.8 Detail view of the countersink, 2x, big enough to show the d11 circle; `diameter` dimension in the detail
  = 11. Add a projected view from the front view (`fold`), then delete it.
- 6.9 `se_drawing_view` edit: move the iso view; rescale it; give it a caption and show it. Broken-out section
  on the front view around the blind hole, 60 deep; screenshot; remove it.
- 6.10 `se_sheet` add a second sheet named "Details", size A4; add a base view of `base.par` there (iso);
  resize that sheet to A3 and rename it "Sheet B". Screenshot each sheet (`sheet` argument).
- 6.11 `se_properties` set on the draft: Title "EVAL-100 BASE PLATE", Author "eval", Document Number
  "EVAL-101-D", Revision "A". Screenshot sheet 1 and read the title block: do the fields show?
- 6.12 Associativity. Save as `W\base.dft`. Open `base.par`, set `slot_length` to "35 mm", save it. In the
  draft, `se_drawing_view` update, first without `force` (record whether `force` was needed). Checkpoint: the views are up to date, and the slot's two arcs in the top
  view are 35 apart (add a `distance` dimension between their centres). Set `slot_length` back to "30 mm",
  save, close the part, update again: 30.
- 6.13 Export the draft to `.pdf` and `.dxf` (check the files). Save. Look at the final screenshot of sheet 1
  and describe any clutter, overlap or text off the sheet.

### Stage 7. Drawing 2, the assembly (built by hand)

- 7.1 `se_document` new, kind `draft`. `se_sheet` edit the first sheet to A2. `se_drawing_view` add a base view
  with `model` = `W\rig.asm`, orientation front, at a scale you choose; add projected views (top by
  `orientation`, a side view by `fold`: record which orientation it returns and what the result says about
  it); add an iso base view at least 40 mm clear of the title block and the right border, so that its balloons
  have room. Checkpoint: four views on the sheet, none overlapping.
- 7.2 `se_parts_list` on the iso view with balloons. Checkpoint: quantities bracket 2, bushing 2, pin 4, base
  1, cover 1, spring 1, clamp 1, and either drive 1 or shaft 1 + gear 1 (record which); one balloon per row;
  nothing overlapping or off the sheet.
- 7.3 `se_parts_list` edit: show three columns only; number the items 10, 20, 30, ... . Action `balloons` on the
  top view. An unknown `saved_settings` name is refused with a list of the known ones. Delete the parts list
  by index, then add it again with defaults.
- 7.4 A section view of the top view along the shaft axis (y = 60). Screenshot. Describe which parts appear
  and which of them are shown cut.
- 7.5 `se_properties` set a title. Export `.pdf` and `.dwg`. Save as `W\rig.dft`.

### Stage 8. The escape hatches

- 8.1 Open `W\gear.par`. `se_inspect`: read the volume of its body through a dotted path (use `se_api` to find
  the property). Checkpoint: equal to what the tools gave (I1). One path that ends in a collection, to see how
  it is summarised. Close the part.
- 8.2 `se_run_python`: for `rig.asm`, found by name among `app.Documents`, return the occurrence count and each
  occurrence's name. Checkpoint: equal to `se_occurrences` list (I7). One snippet with a deliberate error
  (a name that does not exist): the call fails as a tool error with the Python message, and the server still
  answers the next call.
- 8.3 `se_document` activate each of your open documents once, then `se_status`: the active document is the
  one you activated last.

### Stage 9. Clean up

Before closing each document you opened, `se_status`: it is not dirty unless a step changed it after its last
save, or a call said it did (a result's note; list the calls since the last save). Checkpoint per document. Then
close each by name (save none of them again; use `discard_changes` only where a document is dirty because of a
step above, and say which). `se_status`: the documents from step 0.1, and only those, are
open, with their original dirty flags (I10). Leave `W` on disk and give its path in the report.

## 5. If something blocks you

- A part cannot be built as specified: build the nearest shape that keeps its interfaces (the bores, the faces
  the assembly uses), record the difference, and recompute the later checkpoints that depend on it.
- A relation cannot be added: place the occurrence by coordinates from the layout in section 4 and ground it.
- A drawing step fails: go on with the next one; drawing steps are mostly independent.
- A sheet has no room for another view: record what the tool said, delete a view an earlier step no longer
  needs, or put the new view on the second sheet.
- Solid Edge stops answering: stop and report. Do not kill or restart it.

## 6. Coverage matrix

Every row must be called at least once; the report gives each one a result.

| Tool | Actions / variants to cover |
|---|---|
| `se_status` | plain; `selection` |
| `se_help` | modelling, synchronous, assembly, drawing, scripting, toolsets |
| `se_api` | search; describe (member; enum value) |
| `se_document` | new (part, synchronous part, assembly, draft); open; activate; save (Save As, in place, refused overwrite); close (refused, with discard); export (.stp .x_t .stl .png .pdf .dxf .dwg) |
| `se_document_info` | part; assembly; draft |
| `se_properties` | list; set (standard, custom, delete a custom one) |
| `se_variables` | list (with a pattern); set (value, formula, create) |
| `se_list_faces` | part; occurrence; path into a subassembly; filters geometry, normal, radius |
| `se_physical_properties` | list_materials; material; density; assembly; units in |
| `se_screenshot` | part, assembly, draft sheet; renderer window and model; `save_to`; views iso, top, front |
| `se_inspect` | scalar; collection |
| `se_run_python` | result; error |
| `se_features` | list; info; edit (extrude, revolve, pattern, shell, draft); edit_sketch; rename; reorder; rollback and roll forward; delete; suppress and unsuppress; mode (show, switch) |
| `se_part_geometry` | after features |
| `se_extrude` | add; cut; through all; on a face; offset plane; named shapes; rectangle, circle, slot, nested shapes; thin wall; units cm |
| `se_revolve` | add; cut |
| `se_edges` | list (filters); round; chamfer |
| `se_hole` | simple; counterbore; countersink; threaded; blind with drill point; several positions; on a side face |
| `se_pattern` | rectangular; circular |
| `se_mirror` | about an offset plane |
| `se_face_feature` | shell; draft |
| `se_sketch_feature` | loft; sweep; rib; helix (add, cut) |
| `se_sync_edit` | dimensions; set_dimension; move; rotate; radius; delete |
| `se_occurrences` | list; place (loose, with position and rotation, a subassembly); move (translate, absolute); ground (on, off); delete |
| `se_relations` | list (all, one occurrence); add mate, align, axial, angle, tangent, gear, center_plane, rigid_set; with a subassembly path; delete |
| `se_check_interference` | whole assembly; occurrences against others, a list, itself; a path |
| `se_measure` | occurrences; faces; a path |
| `se_assembly_pattern` | list; create feature, duplicate, along_curve; delete |
| `se_create_drawing` | part |
| `se_drawing_info` | after each kind of change |
| `se_drawing_view` | add base, projected (orientation, fold), detail, section (straight, stepped, aligned, section only); edit (move, scale, caption, broken-out, remove); delete; update |
| `se_list_view_geometry` | all; one kind |
| `se_dimension` | add overall, length, distance, diameter, radius, hole_callout, center_mark, centerlines, model; delete |
| `se_parts_list` | add; edit; balloons; delete |
| `se_hole_table` | add (all holes; chosen holes with an origin); delete |
| `se_sheet` | add; edit (resize, rename) |

## 7. The report

Write `evals/reports/<YYYY-MM-DD>-v<server version>-<git short sha>.md` in the repository (create the folder if
needed; add `-dirty` to the sha if `git status --short` lists changes under `src/`). Do not commit it unless
asked. Use this layout:

1. **Header.** Date, run id, model that ran the evaluation, server version, git sha and dirty state, Solid Edge
   version, working folder `W`, wall time, number of tool calls, number of retries.
2. **Scores.**
   - Checkpoints: passed / failed / blocked / skipped, per stage and in total.
   - Coverage: matrix rows that worked / were called.
   - Findings by severity and by category.
   - If earlier reports exist in `evals/reports/`, a comparison with the latest one: findings fixed, findings
     still open, new findings, and the change in each score.
3. **Findings**, most severe first. For each: an id, a one-line title, severity, category, the stage and step,
   the exact call (tool and arguments), what came back, what was expected and why, whether it reproduced on a
   second try, and the workaround used if any.
   - Severity: **S1** crash, hang, a dialog that blocks, data loss, or a user document touched. **S2** a wrong
     result reported as success, or a failure that leaves the model changed. **S3** a tool cannot do what its
     description says, or two tools disagree. **S4** a misleading message, a naming or unit inconsistency, a
     gap in the descriptions, a needless extra call.
   - Category: BUG, INCONSISTENCY, ERROR-QUALITY, DOCS, PERFORMANCE, LIMITATION (a limit that `roadmap.md`
     already lists: name the entry; these do not count against the score), EVAL-SPEC (this file is wrong).
4. **Checkpoint table.** One row per step of section 4: expected, measured, result.
5. **Coverage table.** The matrix of section 6 with a result per row.
6. **Observations.** What cost the most attempts; where the descriptions or `se_help` misled or were silent;
   what each screenshot showed; slow calls and oversized responses; behaviour you had to discover by trial
   (for example which side a dimension edit moves, or the sign of an offset).
7. **Changes to make to this evaluation**, if any (EVAL-SPEC items, steps that were ambiguous, expected values
   to correct in `evals/expected_values.py`).

End your reply to the user with the scores, the three most severe findings, and the path of the report.
