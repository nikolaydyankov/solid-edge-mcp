# Recipes (Python ports of SDK samples)

Python translations of the VB/C# samples in the SDK help ([`../sdk-2022/`](../sdk-2022/)) and the community repos
([`../community/`](../community/)). Sections marked ✅ were verified live on Solid Edge 2026 and are what
[`src/solid_edge_mcp/model_ops.py`](../../src/solid_edge_mcp/model_ops.py) does; the rest (⚠️) are untested ports.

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
doc.SaveCopyAs(r"C:\out\bracket.stp")        # ✅ export by extension (.stp .x_t .stl verified); doc keeps its name
doc.Close(False)                              # SaveChanges=False
```

Document type of whatever is active: `app.ActiveDocumentType` (1 part, 2 draft, 3 assembly, 4 sheet metal, 6 weldment).
Reading files without opening Solid Edge's UI: `SolidEdge.FileProperties` (properties) or `RevisionManager.Application`
(links/where-used) — see the [`RevisionManager`](../api-reference/RevisionManager/README.md) reference.

## Sketch a profile and extrude the base feature ✅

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

model = doc.Models.AddFiniteExtrudedProtrusion(1, [profile], 2, 0.020)   # plain list! 2 = igRight (+normal), 20 mm
profile.Visible = False
```

Verified details:
* Pass object arrays as a **plain Python list**; `VARIANT(VT_ARRAY|VT_DISPATCH, …)` raises in pywin32.
* Sketch (u, v) axes: Top → (X, Y), Right → (Y, Z), Front → (X, Z); `profile.Convert2DCoordinate(u, v)` returns
  the 3D point. "Normal" = u × v: Top +Z, Right +X, **Front −Y**. `igRight`(2) extrudes along it, `igLeft`(1)
  against it, `igSymmetric`(3) both ways with the distance as total.
* Holes inside an outer loop need `profile.End(igProfileClosed | igProfileAllowNested)` (1 | 8192); with only
  `igProfileClosed` End returns −113 and the feature has no body. Solid Edge then splits the loops into separate
  profiles of the same `ProfileSet` — hide all of them, not just the one you created.
* A profile used by a feature is deleted with it; never reuse one profile for a second attempt.
* `Model.Body` proxies go stale after any recompute — re-read `doc.Models.Item(1).Body` each time.
* A geometrically impossible feature is usually **created with `Status == igFeatureFailed`** (1216476311) instead
  of raising; check `feature.Status == igFeatureOK` (1216476310) and `feature.Delete()` if not.

Circles: `profile.Circles2d.AddByCenterRadius(x, y, r)`. Arcs: `profile.Arcs2d.AddByCenterStartEnd(cx, cy, sx, sy, ex, ey)`.

## Add features to an existing model ✅

```python
model = doc.Models.Item(1)
# cut a through-all hole from a circle sketched on a plane offset 20 mm above Top
plane = doc.RefPlanes.AddParallelByDistance(doc.RefPlanes.Item(1), 0.020, 2)   # 2 = igNormalSide
prof = doc.ProfileSets.Add().Profiles.Add(plane)
prof.Circles2d.AddByCenterRadius(0.05, 0.025, 0.008)
prof.End(1)
cut = model.ExtrudedCutouts.AddThroughAll(prof, 1, 1)   # ProfileSide, ProfilePlaneSide igLeft = down (-normal); both ways: igBoth=6
# second protrusion on top of the base
boss = model.ExtrudedProtrusions.AddFinite(prof, 2, 2, 0.010)
```

Revolve: draw the axis line in the same profile, `axis = prof.SetAxisOfRevolution(line)`, `End(1 | 8192 | 16)`
(16 = igProfileRefAxisRequired), then `model.RevolvedProtrusions.AddFinite(prof, axis, 2, 2, math.radians(360))`
(Profile, RefAxis, ProfileSide, ProfilePlaneSide, Angle) or `RevolvedCutouts.AddFinite(...)`; base feature:
`doc.Models.AddFiniteRevolvedProtrusion(1, [prof], axis, 2, angle)`.

Rounds/chamfers: pass a flat list of edges, one radius per edge —
`model.Rounds.Add(len(edges), edges, [0.003] * len(edges))`, `model.Chamfers.AddEqualSetback(len(edges), edges, 0.001)`.
Edges come from `model.Body.Edges(1)` (igQueryAll) or `feature.Edges(1)`; `edge.GetEndPoints()`, `edge.GetRange()`
and `edge.Geometry` (a `Line`/`Circle`/… with `Radius`, `GetCenterPoint()`) identify them.

## Sketching on a model face ✅

```python
face = ...                                          # a planar Face from model.Body.Faces(1)
pl = doc.RefPlanes.AddParallelByDistance(face, 0.0, 2)   # distance > 0 with igNormalSide (2) = away from the body
o, n, u = pl.GetRootPoint(), pl.GetNormal(), pl.GetReferenceDirection()   # v = n x u
prof = doc.ProfileSets.Add().Profiles.Add(pl)       # Profiles.Add(face) itself fails
```

* The plane's normal always points out of the body (whatever the side flag). Its origin is the face centre, and
  its u axis is `GetReferenceDirection()` (identical to the profile's `Convert2DCoordinate` axes). On faces
  parallel to a base plane the axes are the base plane's with one possibly flipped: bottom (X, -Y), left (-Y, Z),
  back (-X, Z). On inclined faces they are rotated arbitrarily.
* The plane is associative: change the depth of the feature under it and sketches on it follow.
* **Mirrored axes flip loop winding**, and Solid Edge picks the material side of a closed profile from it: drawing
  a slot with mapped coordinates on the back face cut everything *outside* the slot. Draw lines/arcs end -> start
  on mirrored frames (circles are fine). The server does this in `model_ops._MappedProfile`.
* **Unused face planes are fragile.** Solid Edge deletes a face plane that nothing uses at the next recompute,
  and afterwards every new plane on that face comes out degenerate: origin (0,0,0), normal +Z, `Status` still OK.
  `RefPlane.Delete()` on an unused face plane raises E_INVALIDARG, but deleting the profile set that uses it
  removes the plane too. So create the plane right before the feature that uses it, and check `GetRootPoint`
  / `GetNormal` before use.
* Holes with several positions (seed hole + `UserDefinedPatterns.AddByProfiles`) can't be patterned or mirrored:
  `AddByRectangularEx` / `MirrorCopies.Add` raise E_FAIL.

## Sketch dimensions and relations ✅

```python
L, R, D = prof.Lines2d, prof.Relations2d, prof.Dimensions     # before prof.End(...)
R.AddHorizontal(line); R.AddVertical(line)
dm = D.AddLength(line); dm.Constraint = True                    # driving: edits move the geometry
dm = D.AddCircularDiameter(circle_or_arc); dm.Constraint = True
ref = prof.ProjectRefPlane(doc.RefPlanes.Item(2))               # Right plane -> line x = 0 in a Top sketch
dm = D.AddDistanceBetweenObjects(circle, cx, cy, 0, True, ref, 0, cy, 0, False)   # keypoint True: the centre
dm.SetOrientation(0)                                            # 0 horizontal, 1 vertical (native profile axes)
dm.Constraint = True
doc.Variables.PutName(dm, "hole_x")                             # then Variables.Edit("hole_x", "40") moves it
```

* Keypoint indices: line start 0, end 1, **middle 2**; arc/circle centre 0 (arc start 1, end 2).
* Base planes: `RefPlanes.Item(1)` Top, `(2)` Right, `(3)` Front. `ProjectRefPlane` works for planes
  perpendicular to the sketch (also on face planes) and gives a line in the sketch.
* `AddDistanceBetweenObjects` measures **horizontally by default**, even from a point to a horizontal line (it
  then measures to an end of that line): always `SetOrientation`, and check `Value` before `Constraint = True`.
* A distance of 0 doesn't work as a dimension (it measures some other keypoint): use
  `AddPointOn(obj, keypoint, ref_line)` instead.
* `AddSymmetric(axis, line1, line2)` fails (E_FAIL) when the axis is a projected reference plane; it works about an
  ordinary construction line (`ToggleConstruction`). The server centres a rectangle with a construction diagonal
  instead and positions its midpoint (keypoint 2), so width/height edits keep the centre.
* The optional `guaranteed_ok` argument of the Relations2d methods must be left out from pywin32: passing `True`
  raises.
* Editing a driving dimension with `Variables.Edit(name, "150 mm")` recomputes the feature, like a feature-extent
  variable.

## Holes, patterns, mirror copies ✅

```python
import pythoncom
plane = doc.RefPlanes.AddParallelByDistance(doc.RefPlanes.Item(1), 0.010, 2)   # top face of a 10 mm plate
ps = doc.ProfileSets.Add(); prof = ps.Profiles.Add(plane)
for u, v in [(0.04, 0.05), (0.08, 0.05)]:
    prof.Holes2d.Add(u, v)
prof.End(1)                                        # splits the points: ps.Profiles.Count == 2, one Hole2d each
profiles = [ps.Profiles.Item(i) for i in range(1, ps.Profiles.Count + 1)]
hd = doc.HoleDataCollection.Add(33, 0.0066)        # igRegularHole; 34 counterbore, 35 countersink
hd.CounterboreDiameter = 0.011; hd.CounterboreDepth = 0.0044   # (on a 34) - set sizes as properties
hole = model.Holes.AddThroughAll(profiles[0], 1, hd)           # or AddFinite(profile, side, depth, hd)
model.UserDefinedPatterns.AddByProfiles(len(profiles), profiles, hole)   # the other points; merges into Hole_n
```

* `side` igLeft (1) drills against the plane normal (down into a plate from its top face), igRight (2) along it.
  A hole that misses the body comes back with `Status` igFeatureFailed: delete it and retry the other side.
  **Deleting a failed hole also disconnects its HoleData and its offset ref plane** ("Object is not connected to
  server" on reuse): rebuild both for the retry.
* A hole only drills its own profile: with several points, `AddFinite`/`AddThroughAll` on the first profile cuts
  one hole. `UserDefinedPatterns.AddByProfiles(n, all_profiles, seed_hole)` adds the rest, and PathFinder shows a
  single hole feature (same as the SDK sample `PartHelper.CreateHolePattern`).
* `HoleDataCollection.Add(type, diameter, ...)` ignores most optional sizes in favour of the user's saved hole
  defaults, so set `CounterboreDiameter`, `CounterboreDepth`, `CountersinkDiameter`, `CountersinkAngle` (degrees),
  `BottomAngle` (drill point, degrees) as properties. Pass `pythoncom.Missing`, never `None`, for skipped optional
  VARIANT arguments.
* Tapped holes: keep HoleType 33 and set `Standard = "ISO Metric"`, `TreatmentType = 37` (igTappedHole),
  `Size = "M8"`; `HoleDiameter` becomes the tap drill (6.647 for M8, also `ThreadMinorDiameter`). Set
  `ThreadDepthMethod = 99` (igFull, reads back 44) or only 2 mm is threaded; `13` + `ThreadDepth` for finite.
  Unknown sizes are accepted silently ("M7.3" turns into a 0.25 mm hole), so check `Size`/`ThreadNominalDiameter`
  afterwards. HoleType 37 itself gives a counterdrill hole.
* Patterns: `model.Patterns.AddByRectangularEx(n, feats, plane, count_u, count_v, step_u, step_v, 0.0, 2, 1, 0)`
  and `AddByCircularEx(n, feats, plane, count, spacing_rad, axis_point_3d, 2, 1, not_full_circle, 0)`. The last
  argument is PatternType: use 0 (seSmartPattern). The default fast pattern fails once copies leave the parent
  feature's neighbourhood. Directions are the plane's +u/+v (the sketch axes). A copy that lands on an existing,
  identical hole gives igFeatureWarned.
* Mirror: `model.MirrorCopies.Add(plane, n, feats)`.
* Failed features have `Status == 1216476311` (igFeatureFailed); OK is `1216476310`.

## Shell, draft, rib, loft, sweep (v0.13) ✅

```python
model.Thinwalls.Add(4, 0.003, [top_face])            # igInside, 3 mm, open faces; omit the list for a closed shell
model.Drafts.Add(plane_or_planar_face, n, faces, [rad] * n, side)   # side igInside 4 / igOutside 5
pr.Lines2d.AddBy2Points(...); pr.End(0)              # open profile (validation 0) for ribs and sweep paths
model.Ribs.Add(pr, 9, 12, material_side, 3, 0.005)   # igExtend, igThkNormalToProfilePlane, side 1/2, igSymmetric
model.LoftedProtrusions.AddSimple(n, profiles, [48] * n, origins, 1, 44, 44)   # also LoftedCutouts
doc.Models.AddLoftedProtrusion(n, profiles, [48] * n, origins, 0, 1, 44, 0.0, None, 44, 0.0, None, 44, 0.0, 44, 0.0)
model.SweptProtrusions.Add(1, [path], [48], 1, [section], [48], [origin], 0, 1, 44, 0.0, None, 44, 0.0, None)
doc.Models.AddSweptProtrusion(<same arguments>)      # base feature; SweptCutouts.Add for cuts
```

* Drafts: igInside makes the part grow going along the neutral plane's normal, igOutside shrink. With a face as
  the neutral plane its outward normal counts. `se_face_feature` picks the side from where the body's centre lies.
  Faces from `ExtrudedProtrusion.SideFaces` or `Body.Faces`; side 1/2 (igLeft/igRight) raise E_FAIL.
* Ribs: which `MaterialSide` reaches the body depends on the line direction; try igRight, then igLeft (the other
  comes back igFeatureFailed). The line is extended to the faces it runs towards.
* Loft/sweep origins: a 2D point per section in the profile's own coordinates (a vertex, e.g.
  `Lines2d.Item(1).GetStartPoint()`), `0` for circles. `SegmentMaps` = 0.
* Threads on cylinders (`Threads.Add(holedata, 1, [cylinder], [end_face])`) fail with E_INVALIDARG whatever the
  argument types; not usable.

## Editing existing features (v0.13) ✅

```python
t, side, depth = ext.GetDirection1Extent()           # extrude/cutout; revolves give an angle
ext.ApplyDirection1Extent(13, 3, 0.03, None, 0)      # igFinite, igSymmetric, 30 mm; 5th arg (by-ref flags) required
cut.ApplyDirection1Extent(16, side, 0.0, None, 0)    # igThroughAll (side igBoth 6 when symmetric)
rev.ApplyDirection1Extent(17, side, 2 * math.pi, None, 0)   # igThreeHundredAndSixty
n, radii = rnd.GetConstantRadii(); rnd.SetConstantRadii(n, [0.004] * n)   # one radius per edge set
chamfer.ChamferSetbackValue1 = 0.002; thinwall.Thickness = 0.002; rib.Thickness = 0.008; hole.Depth = 0.012
n, angles = draft.GetDraftAngles(); draft.SetDraftAngles(n, [0.1] * n)
n, dims = feat.GetDimensions()                       # raw PyIDispatch: wrap with win32com.client.dynamic.Dispatch
feat.Name = "Bore"; feat.Reorder(target, True)       # insert before target
model.RollToFeature(feat, True)                      # later features igFeatureRolledBack; roll to the last to undo
```

* Reading `ExtrudedProtrusion.Depth` raises E_FAIL; writing it works. Use `GetDirection1Extent` to read.
* Feature dimensions are variables named `<Feature>_FiniteDepth`, `Round_1_Radii1`, `Thinwall_1_Thickness`,
  `Draft_1_Angles1`, ...; `Profile.Dimensions` (from `GetProfiles`) holds the sketch dimensions.
* New features created while rolled back go in right after the rolled-to feature.
* `Reorder` above a feature the moved one depends on raises; `com_type` of a shell is `ThinWall`.
* A round larger than its faces (r40 on a 60 mm wide plate) can come back igFeatureOK with odd geometry.

## More part features (v0.14) ✅

```python
from win32com.client import VARIANT
import pythoncom
# loft/sweep origins: a VARIANT array of VARIANTs; a plain [[u, v], [u, v]] list goes over as a 2D array and a loft
# between two polygons then fails with E_FAIL
origins = VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_VARIANT,
                  [VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [u, v]), VARIANT(pythoncom.VT_I4, 0)])
coll.AddSimple(n, profs, [48] * n, origins, 1, 44, 44, len(guides), guides)   # guide curves: open path profiles
doc.Models.AddLoftedProtrusion(n, profs, [48] * n, origins, 0, 1, 44, 0.0, None, 44, 0.0, None, 44, 0.0, 44, 0.0,
                               len(guides), guides)
doc.Models.AddSweptProtrusion(1, [path], [48], 2, profs, [48, 48], origins, 0, 1, 44, 0.0, None, 44, 0.0, None)
# helix: the section and the axis line share one profile (SetAxisOfRevolution + End(closed | nested | refaxis))
doc.Models.AddFiniteBaseHelix(axis, 29, 1, [pr], 2, height, pitch, turns, 2)   # igStart, side, igRight = right hand
model.HelixProtrusions.AddFinite(axis, 29, 1, [pr], 2, height, pitch, turns, 2)
model.HelixCutouts.AddFinite(axis, 29, 1, [pr], 1, height, pitch, turns, 2)
# thin-wall extrude (40 arguments): closed outline, wall inside it (ThicknessSide igLeft 1)
none2 = (44, 0.0, 44, 44, 0.0, 0, 44, 44, 0.0, 0.0)
args = ((1, [pr], 2, 13, side, depth, None, 0, None) + none2 + (44, 44, 0.0, None, 0, None) + none2
        + (True, False, False, thickness, 1))
model.ExtrudedProtrusions.AddWithThinWall(*args)     # base: doc.Models.AddExtrudedProtrusionWithThinWall(*args)
# pattern layout of an ordered pattern
p2 = pattern.Profile.RectangularPatterns2d.Item(1)   # XCount, YCount, XSpace, YSpace: applied at once
c2 = pattern.Profile.CircularPatterns2d.Item(1)      # set AngularSpacing first, then Count (only Count rebuilds)
# redraw a sketch
_, profs = feat.GetProfiles(); pr = win32com.client.dynamic.Dispatch(profs[0])
for coll in (pr.Dimensions, pr.Relations2d, pr.Lines2d, pr.Arcs2d, pr.Circles2d):
    for i in range(coll.Count, 0, -1): coll.Item(i).Delete()
pr.Circles2d.AddByCenterRadius(u, v, r); pr.End(1 | 8192)   # the feature and the ones after it update
```

* Helix volume = section area x 2 pi x centroid radius x turns (the section stays in the axial plane). A cut whose
  pitch equals the section height failed; keep the pitch larger. Helix parameters can't be read back.
* Thin walls: open outlines gave inconsistent volumes and fail as a base feature; in synchronous mode
  `AddWithThinWall` crashed Solid Edge.
* `GetRectangularPatternData` / `SetRectangularPatternData` / `PatternMethod` raise on these patterns; calling
  `Profile.End` after a pattern change leaves it in a warning state.
* A face sketch's profile has its 2D origin at the face centre, not the model origin: map coordinates through
  `Convert2DCoordinate(0, 0)` / `(1, 0)` / `(0, 1)` before redrawing.
* Solid Edge splits disjoint or overlapping loops into separate profiles of the profile set (two overlapping
  rectangles cut their union).

## Synchronous modelling (v0.14) ✅

```python
doc.ModelingMode = 1                                 # 1 synchronous, 2 ordered; feature.ModelingModeType says which
doc.Models.AddFiniteRevolvedProtrusionSync(1, [pr], axis, side, angle)          # base revolve
model.RevolvedProtrusions.AddFiniteSync(pr, axis, 2, side, angle)               # RevolvedCutouts: igLeft 1
model.Holes.AddSync(n, profiles, side, 16, 0.0, hole_data)   # 16 through all / 13 finite; ordered Holes.Add cuts nothing
model.MirrorCopies.AddSync(n, feats, plane, False)
model.Thinwalls.Add(4, t, model.Body.CreateCollection(1, n, faces))             # a Python list throws
doc.Models.AddFiniteBaseHelixSync(...); model.HelixProtrusions.AddFiniteSync(...); HelixCutouts.AddFiniteSync(...)
pmi = doc.PMI_ByModelState(); pmi = pmi[0] if isinstance(pmi, tuple) else pmi
dim = pmi.Dimensions.Item(1)                         # VariableTableName, Value, StatusOfDimension, Constraint
dim.Constraint = True; dim.SetPMIEditDirection(3); dim.Value = 0.12             # lock first, or nothing moves
model.SyncLinearMove(n, faces, 0, 1, None, *start, *direction, None, distance, False, False)
model.SyncRotate(n, faces, 0, 1, None, *axis_a, None, *axis_b, angle_rad, False, False)
model.DeleteFaces.Add(face_or_collection)            # works, then raises E_NOINTERFACE: check the geometry
```

* Extrudes, cuts, rounds, chamfers, patterns, drafts, ribs, lofts and sweeps use the ordered calls; the feature
  follows the document mode. A synchronous feature consumes its sketch: the sketch dimensions become PMI
  dimensions; named ones keep their names, unnamed ones become `Linear_3`, `Circle_Diameter_1`.
* `StatusOfDimension`: 4 driven (unlocked; value and `Variables.Edit` silently do nothing), 3 driving (locked),
  6 not drivable (positions to base planes). `PMI.Dimensions.Add*` returns None and adds nothing.
* `SyncRadiate` needs all 8 arguments including by-ref out arrays, so it goes through a raw `Invoke`:
  `ole.Invoke(dispid, 0, 1, True, n, VARIANT(VT_ARRAY | VT_DISPATCH, faces), delta, True, VARIANT(VT_BYREF |
  VT_I4, 0), VARIANT(VT_BYREF | VT_ARRAY | VT_R8, ()), VARIANT(VT_BYREF | VT_ARRAY | VT_I4, ()),
  VARIANT(VT_BYREF | VT_ARRAY | VT_DISPATCH, ()))`.
* An edit Solid Edge can't make (radius change on a hole feature's face) opens a modal "The requested
  modification cannot be made" box even with `DisplayAlerts = False`, and the COM call waits for someone to
  click OK. `dialogs.DialogGuard` watches the Solid Edge process for new OK-only `#32770` boxes during a write
  operation (`model_ops.quiet`), clicks OK and fails with their text; other new boxes are reported to the caller
  after 20 s by the COM worker.
* `FaceMoves.Add`, `FaceOffsets.Add` and `DeleteHoles` had no effect or failed.

## Variables (dimensions & user variables) ✅

```python
vars_ = doc.Variables
for v in vars_.Query("*"):                        # VariableList
    print(v.DisplayName, v.Value, v.Formula)
vars_.Add("Thickness", "5 mm")                     # formula text is in display units; Value is in meters
vars_.Edit("Thickness", "8 mm")
vars_.Edit("ExtrudedProtrusion_1_FiniteDepth", "Thickness*2")   # dimensions work too; the model recomputes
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

Verified (v0.7): `Properties.Save()` commits to the **open document only**: it becomes dirty and the file on disk
is unchanged until the document is saved. `ProjectInformation` holds `Document Number`, `Revision`, `Project
Name`. Deleting a custom property (`prop.Delete()`) works but leaves an already fetched PropertySet with a stale
`Count` (the next `Item(i)` past the end raises DISP_E_BADINDEX), so fetch `props.Item("Custom")` again afterwards.
Drafts cache property text: after changing properties call `draft.UpdatePropertyTextCacheAndDisplay()` or the
title block (property text such as `%{Title}`, `%{Document Number}`) keeps showing the old values.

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

## Assemblies ✅

```python
asm = app.Documents.Add("SolidEdge.AssemblyDocument")
plate = asm.Occurrences.AddByFilename(r"C:\data\plate.par")                     # grounded automatically
pin = asm.Occurrences.AddWithTransform(r"C:\data\pin.par", 0.05, 0.0, 0.02,    # also grounded automatically
                                       0.0, 0.0, math.pi / 2)
x, y, z, ax, ay, az = pin.GetTransform()
m = pin.GetMatrix()        # 16 doubles, row-major: rows 0-2 = part X/Y/Z axes in assembly coords, [12:15] = origin
pin.PutTransform(0.1, 0.2, 0.3, ax, ay, az)   # works grounded or not; angles: about fixed X, then Y, then Z
```

* `pin.Move(dx, dy, dz)` raises E_FAIL on an **ungrounded** occurrence; use `GetTransform` + `PutTransform`.
* Every placed occurrence gets a `GroundRelation3d`; delete it (`occ.Relations3d.Item(i).Delete()` where
  `Type == igGroundRelation3d`) before mating the part, or the relation over-constrains it.

### Relations (mates)

```python
def face_by_id(occ, fid):                      # Face.ID is stable while the part's topology is unchanged
    faces = occ.OccurrenceDocument.Models.Item(1).Body.Faces(1)
    return next(faces.Item(i) for i in range(1, faces.Count + 1) if faces.Item(i).ID == fid)

top = asm.CreateReference(plate, face_by_id(plate, 26))
under = asm.CreateReference(pin, face_by_id(pin, 70))
mate = asm.Relations3d.AddPlanar(top, under, True, [0.06, 0.04, 0.01], [0, 0, 0.03])  # True = mate (faces opposed)
mate.Offset = 0.002                              # gap; the relation's NormalsAligned property then reads False
axial = asm.Relations3d.AddAxial(asm.CreateReference(plate, hole_face), asm.CreateReference(pin, shank_face), True)
ref = asm.CreateReference(pin, pin.OccurrenceDocument.RefPlanes.Item(1))           # reference planes work too
print(mate.Status, mate.DetailedStatus)          # Relation3dStatusConstants: 1 = solved
```

* Face data: `face.GetParamRange()`, `face.GetPointAtParam(1, mid)` and `face.GetNormal(1, mid)` return
  `((params), (xyz))` tuples (take the last element). `GetNormal` is the **outward** normal (hole walls point into
  the hole). `face.Geometry` is a `Plane`/`Cylinder`/`Cone`…; `Cylinder.GetAxisVector()`, `GetBasePoint()`, `Radius`.
* The constraining points of `AddPlanar` are only hints; any point on/near the face works.
* Parts inside subassemblies: `occ.GetMatrix()` is relative to the occurrence's own (sub)assembly (multiply up the
  chain; `SubOccurrence.GetMatrix()` is already top-level). References nest:
  `asm.CreateReference(sub_occ, sub_occ.OccurrenceDocument.CreateReference(part_occ_in_sub, face))` works in
  `AddPlanar` etc. (`CreateReference2` gives E_NOINTERFACE; `SubOccurrence.CreateTopologyReference` with a
  `Face.GetReferenceKey` key also works but needs raw Invoke).
* `Relations3d.AddAngular(r1, r2, False, False, measure_ref, None, radians, True, True, ccw)` needs a measure
  element (a plane perpendicular to both; `None` → E_INVALIDARG); `AngularRelation3d.Angle` is writable.
  `AddTangent(r_face, r_cyl, p1, p2, offset_m, half_space_positive)`; `TangentRelation3d.Offset` writable.
* `AssemblyPatterns.CreateEx(name, [occ], asm.CreateReference(plate, part_pattern),
  asm.CreateReference(plate, hole_feature))` copies occurrences to every instance of a part's feature pattern;
  `CreateDuplicateEx(name, n, [occ], from_occ, m, [to_occs])` copies onto other occurrences of the same part;
  `AssemblyPatterns.Delete(name)` removes the pattern and its copies. No rectangular/circular occurrence patterns.

### Physical properties and measuring ✅

```python
mt = app.GetMaterialTable()
libs = mt.GetMaterialLibraryList()[0]                      # ('Materials', 'Materials-DIN', 'Materials-GOST')
n, names = mt.GetMaterialListFromLibrary("Materials")       # 'Steel', 'Aluminum, 6061-T6', ...
mt.ApplyMaterialToDoc(part_doc, "Steel", "Materials")       # stores material + density, recomputes
mt.GetCurrentMaterialName(part_doc); mt.GetMaterialPropValueFromDoc(part_doc, 23)   # 23 = density, kg/m^3
m = part_doc.Models.Item(1)
vol, area, mass, cog, cov, glob, princ, axes, radii, acc, st = m.ComputePhysicalProperties(7850.0, 0.001)  # stores
m.ComputePhysicalPropertiesWithSpecifiedDensity(7850.0, 0.001)   # same tuple, nothing stored
m.GetPhysicalProperties()          # (status 1=ok, density, accuracy, volume, area, mass, cog, ...)
# glob = [Ixx, Iyy, Izz, Ixy, Ixz, Iyz] about the origin, products = integral of x*y dm; princ about the cog
pp = asm.PhysicalProperties
pp.UpdateV2()                      # recompute; returns the part files without density (they count ~0 kg)
mass, vol, area, com, cov, glob, a1, a2, a3, princ, radii, sick, ok = pp.GetAssemblyPhysicalProperties()
dist, p1, p2 = asm.MinimumDistance(occ1, occ2)   # occurrences or references (faces, planes)
dist, p1, p2 = asm.MinimumDistance(occ1, asm.CreateReference(sub_occ, part_occ_in_sub))  # part in a subassembly
```

A subassembly occurrence or a `SubOccurrence` in `MinimumDistance` gives E_FAIL (measure its parts instead);
distances to reference planes come back approximate (20.000022 mm for 20 mm).

### CheckInterference ✅ (raw Invoke only)

pywin32's own argument conversion (late or early bound) gives DISP_E_TYPEMISMATCH / E_INVALIDARG. Calling
`IDispatch.Invoke` directly with VARIANTs of the exact type works:

```python
import pythoncom as V
from win32com.client import VARIANT
arr = lambda objs, byref=True: VARIANT((V.VT_BYREF if byref else 0) | V.VT_ARRAY | V.VT_DISPATCH,
                                       tuple(o._oleobj_ for o in objs))
nf = VARIANT(V.VT_ERROR, -2147352572)                        # omitted optional argument
status = VARIANT(V.VT_BYREF | V.VT_I4, 0)
num = VARIANT(V.VT_BYREF | V.VT_VARIANT, 0)                 # must hold 0, not None (VT_NULL -> E_INVALIDARG)
parts1, parts2 = arr([]), arr([])                           # typed empty arrays, filled with the pairs
empty = lambda: VARIANT(V.VT_BYREF | V.VT_VARIANT, V.Empty)
ole = asm._oleobj_
ole.Invoke(ole.GetIDsOfNames("CheckInterference"), 0, V.DISPATCH_METHOD, True,
           1, arr([pin]), status, 2,                        # Set1 vs all others (InterferenceComparisonConstants)
           nf, nf, False, report_path, 15,                  # report: part names, CGs, interference CG + volume
           num, parts1, parts2, empty(), empty(), False)
print(status.value, num.value, [x for x in parts1.value])   # 2 = confirmed; pairs set1[i] / other[i]
```

The text report (ReportType 15) lists per pair the parts, "Interference Volume 785.398 mm^3" and its location. The
win32com dynamic wrapper (`asm.CheckInterference(...)`) ignores VARIANT wrappers because it applies the type
library's types; only raw `Invoke` keeps them. The same trick reads `[in,out] SAFEARRAY(Object)*` outputs such as
`Pattern.GetInputFeatures` and `AssemblyPattern.GetOccurrences`.
* **makepy caveat:** generating a gen_py module (`gencache.EnsureModule`) for a Solid Edge library makes
  `win32com.client.GetActiveObject` return early-bound wrappers with different out-parameter handling
  (`GetMatrix()` then requires an argument). The server always uses `win32com.client.dynamic.Dispatch`.
* Closing a modified assembly can raise a modal **"Save Configuration"** dialog that blocks COM; set
  `app.DisplayAlerts = False` around `Close`.

### Assembly follow-ups (v0.10) ✅

* **Rigid set.** `asm.Relations3d.AddRigidSet(n, [occ1, occ2, ...])` works with dynamic dispatch (top-level
  occurrences). A later mate on one member moves the whole set.
* **Centre plane.** `AddCenterPlane(place1, place2, target1, target2, p1, p2, p3, p4)` with two placement faces
  (references on the moving occurrence) and two target faces, plus a point on each (model m): the placement pair
  is centred between the target pair. One placement face with `None` (or Nothing + an empty point array) for the
  second fails; pass the **same face twice** (and its point twice) to centre that face itself.
* **Gear.** `AddGear(ref1, ref2, gearType, ratioType, r1, r2, flip)`: gearType 0 rotary-rotary, 1 rack, 2 linear;
  ratioType 0 turns, 1 teeth. Two pins already axial in two holes solve with status
  `igRelation3dStatusSolved`.
* **Interference with parts inside a subassembly.** Put `asm.CreateReference(sub_occ, inner_occ)` (the inner
  occurrence from `sub_occ.OccurrenceDocument.Occurrences`) in Set1 or Set2 of `CheckInterference`: only that part
  is checked. A `SubOccurrence` is refused. The returned pair objects for references have no `Name`.
* **Pattern along a curve.** Draw the curve in an assembly layout:
  `Layouts.Add` needs a raw Invoke (`_raw(asm.Layouts, "Add", plane._oleobj_, False, VARIANT(VT_BYREF|VT_VARIANT,
  Empty))`, else type mismatch). `AsmRefPlanes` 1 = Top (layout (u, v) = model (x, y)), 2 = Right (y, z),
  3 = Front (x, z); `AddParallelByDistance(base, d, 2)` offsets along +Z / +X / -Y. Draw with `Profile.Lines2d`,
  join with `Relations2d.AddKeypoint`, then **`Profile.End(0)`**: without it `CreateAlongCurveEx2` fails
  intermittently with 0x80040225. `Profile.CurveBody.Curves` is 1-based (not in drawing order);
  `Curve.CurveVertices.Item(k)` (1-based) `.GetPointData()` gives model coordinates. Then (raw Invoke):
  `CreateAlongCurveEx2(nsrc, occs, ncurves, curves, anchor_vertex, 2 (right side), 0.0, 2 (fixed spacing), count,
  spacing, 0, occs, Nothing, 0, 0.0, 0, 0, 0.0, rotate 0/1, 0, Nothing, name)`. Count includes the source; copies
  sit at that distance along the polyline (round corners). The anchor must be a curve end vertex at the source.
  Fit spacing (offset type 0) errors, and the left side with fit crashed Solid Edge ("server threw an exception").
  Arcs work too (`Arcs2d.AddByCenterStartEnd`, keypoints start 1 / end 2): copies are spaced along the arc length
  and with transform 1 turned with the tangent. `Layout.Name` and `AsmRefPlane.Name` are writable: name them after
  the pattern, since `AssemblyPatterns.Delete(name)` leaves the layout and its plane behind.
  `AssemblyPattern.Delete()` fails; use `AssemblyPatterns.Delete(name)`.
* **Cam.** `Relations3d.AddPlanarCam(follower_ref, [cam_face_refs])` works with dynamic dispatch (a pin's
  cylinder on the side faces of a slot-shaped cam: status solved), but the follower always ends up on the
  material side of the cam faces: 10 mm from the slot's spine (inside a solid cam of radius 15) whatever the start
  position, and inside the block next to a groove cam. `CamFollowerRelation3d` has no flip/offset. A single arc
  face as the cam made Solid Edge throw ("The server threw an exception"). Not exposed.
* **Adjustable subassemblies.** Setting `Occurrence.Adjustable = True` reads back False (dynamic put and raw
  `DISPATCH_PROPERTYPUT` alike); `hasattr(occ, "SetAdjustable")` is True only because dynamic dispatch probes names
  lazily: calling it raises AttributeError. A relation from a top-level
  part to a nested reference (`asm.CreateReference(sub, sub_doc.CreateReference(inner, face))`) moved the inner
  occurrence but made the subassembly document dirty; not exposed.

## Drafts ✅

```python
draft = app.Documents.Add("SolidEdge.DraftDocument")      # default template: ISO, A2 wide, first-angle
sheet = draft.ActiveSheet
sheet.SheetSetup.SheetSizeOption = 31                       # igIsoA3Wide (PaperSizeConstants)
sheet.Background = draft.Sections.BackgroundSection.Sheets.Item("A3-Sheet")   # matching border/title block
link = draft.ModelLinks.Add(r"C:\data\plate.par")
dvs = sheet.DrawingViews
# AddPartView(ModelLink, ViewOrientationConstants, Scale, x, y, PartDrawingViewTypeConstants)
front = dvs.AddPartView(link, 4, 1.0, 0.20, 0.20, 0)       # igFrontView=4, sePartDesignedView=0
# assemblies: dvs.AddAssemblyView(link, orient, scale, x, y, 0); sheet metal: AddSheetMetalView(...)
below = dvs.AddByFold(front, 2, 0.20, 0.12)                # igFoldDown=2 -> TOP view in first-angle
iso = dvs.AddPartView(link, 9, 1.0, 0.33, 0.12, 0)         # igTopFrontRightView
detail = dvs.AddDetailView(below, cx, cy, 0.012, 2.0, 0.33, 0.25, False)   # envelope center/radius on the sheet
front.ScaleFactor = 0.5          # folded children follow; pictorial/detail views keep their own scale
front.SetOrigin(0.15, 0.20)      # view-box center; folded views stay aligned (moving one moves the other)
front.ViewOrientation()          # (view vector xyz, local X xyz, ViewOrientationConstants)
front.Update(); front.IsUpToDate; front.RetrieveDimensions()   # pull model dimensions into the view
draft.SaveCopyAs(r"C:\out\plate.pdf")                     # also .dxf / .dwg (one PDF page per working sheet)
```

* **Coordinates.** Sheet coordinates are meters from the sheet's lower-left corner. `DrawingView.Range()` is the
  view box on the sheet (≈6.35 mm padding on every side); `GetOrigin`/`SetOrigin` is its center (detail views:
  origin ≠ box center, but moves 1:1). DV geometry (`DVLines2d`, `DVCircles2d`, `DVArcs2d`) is in **model units in
  view space** (1:1, centered); `view.ViewToSheet(x, y)` gives sheet coordinates.
  `GraphicMemberEdgeTypeConstants`: 1 model edge, 2 silhouette.
* **Projection.** `AddByFold` follows the template's standard: in the default ISO (first-angle) template,
  folding *up* from a front view yields the bottom view. The server folds, checks `ViewOrientation()`, and refolds
  the other way if needed.
* **Dimensions** go on `sheet.Dimensions` and must reference `element.Reference`:

```python
dims = sheet.Dimensions
d1 = dims.AddLength(line.Reference)
d2 = dims.AddCircularDiameter(circle.Reference)            # AddRadius, AddRadialDiameter (fails on circles)
x1, y1 = view.ViewToSheet(*line.GetStartPoint())           # pick points are SHEET coordinates
x2, y2 = view.ViewToSheet(*circle.GetCenterPoint())
d3 = dims.AddDistanceBetweenObjects(line.Reference, x1, y1, 0, False, circle.Reference, x2, y2, 0, True)
d3.SetOrientation(1)            # DimensionOrientationConstants: force vertical measurement (see caveat)
d3.TrackDistance = 0.01         # offset of the dimension line from the FIRST element's start point (+x / +y)
d3.Value; d3.Range()            # model meters; box on the sheet incl. extension lines
```

  Passing the DV element itself (no `.Reference`) attaches the dimension at the view-space coordinates, i.e. near
  the sheet origin. Solid Edge picks the measuring axis from the pick points: two horizontal lines of different
  length picked at their ends can come out as the *horizontal* offset between the ends. `SetOrientation` fixes
  that, but applied to a dimension that was already right it can zero it, so the server checks `Value` against
  the expected distance and only then tries `SetOrientation(1)` / `(0)` on fresh copies.
* **Images.** `SheetWindow.FitEx(4)` (igFitSheet) + `SaveAsImage(path, w, h)` works only while the Solid Edge
  window is not minimized (blank image otherwise). `SaveCopyAs("x.png")` on a draft writes a native .dft under
  that name. The server renders the PDF export with pypdfium2 instead.
* Sheets: working sheets are `draft.Sections.WorkingSection.Sheets` (`draft.Sheets` also lists backgrounds and
  per-view sheets); `draft.Sheets.AddSheet(name, 0)` (igWorkingSection), `sheet.Activate()`.

### Drawing content (v0.7) ✅

```python
# section view: cutting line on the parent view, in SHEET coordinates
cp = top.CuttingPlanes.Add()                   # no arguments
pr = cp.Profile                                # DraftProfile
pr.BeginEdit()
pr.Lines2d.AddBy2Points(x0, y, x1, y)          # several lines = stepped cut
pr.EndEdit()
cp.FoldSegment = 1                             # 1-based segment that sets the view direction
cp.ViewSide = 1                                # SectionViewProfileSide: 1 left / 2 right of the line
cp.GetFoldLineWithViewDirection()              # (x1, y1, x2, y2, ex, ey): (ex, ey) points to the EYE
sv = cp.CreateView(0)                          # DraftSectionViewType: 0 standard, 1 revolved (= aligned)
sv.Update()                                    # igXSectionView, caption "SECTION A-A"
# centre marks / lines: switch the radius range checks off, or circles get nothing
view.RetrieveCenterLinesCenterMarks(True, "", True, True, False, False, True, True, True, True, True, True,
                                    False, False)
# parts list + balloons (assembly or part view)
pl = draft.PartsLists.Add(view, "", 1, 1)      # (view, saved settings, AutoBalloon, CreatePartsList)
pl.AnchorPoint = 3                             # TableAnchorPoint igLowerRight
pl.SetOrigin(x, y)
pl.Cell(row, col).value                        # data rows 1..Rows.Count; Columns(i).Header / .Show / .Width
```

* **Sections.** `CreateView` puts the section on top of its parent; move it with `SetOrigin`. It stays aligned:
  moving it across its fold axis drags the parent along, so only move along the viewing direction. The arrows
  point the direction of sight, i.e. opposite to `(ex, ey)`. With `DraftFilePreferences.DVProjectionAngle` 0
  (first angle, the ISO template) the section goes on the side the arrows point to, like a folded view; third
  angle the other way. `ViewSide` can be changed after `CreateView` (then `Update()`). `CuttingPlane` has no
  `Delete`: put it in `draft.SelectSet` and `SelectSet.Delete()`, which also deletes its section view; deleting
  only the section view leaves the cutting line behind (and the next label letter is used anyway).
  `Profile.Validate()` returns 0 for a single line and -1 for a stepped one; both work.
* **Source view.** `DrawingView.SourceDrawingView` is the parent of a detail or section view and the view itself
  for principal/folded views.
* **Detail views.** `AddDetailView(..., Independent=False)` (dependent) has **no** DV geometry (all collections
  empty), so nothing to dimension. `Independent=True` gives the detail its own geometry (and dimensions work);
  its `DrawingViewType` then reads `igPrincipleView`, the caption is still "DETAIL A" and the envelope is still
  drawn on the parent. `RetrieveDimensions()` works on both.
* **Centre marks.** The defaults of `RetrieveCenterLinesCenterMarks` (range checks on, min/max radius 0) give no
  centre marks on circles; with the range checks off a plan view of a plate gets one per hole. They land in
  `sheet.CenterMarks` / `sheet.CenterLines`.
* **Parts lists.** `PartsList.Sheet` and `.DrawingView` read as None, and there is no `Range`: the box is the
  shown columns' `Width` sum by `HeaderRowHeight` + the rows' `RowHeight`, from `GetOrigin` and `AnchorPoint`.
  Default columns in the ISO template: Item Number, File Name (no extension), Author, Quantity (two hidden).
  `PartsLists.Add` on a part view also works (one row). Auto balloons are stacked by Solid Edge (sometimes on the
  table); `Balloon.Range()`, `GetTerminator()` (obj, x, y, z, keypoint) and `Move(x0, y0, x1, y1)` let the
  server lay them out around the view. A balloon shows item number over quantity in the default style.
* **Title block** (ISO A3 background): border at 10 mm, the title block's top edge at y = 60.8 mm from
  x = 267.1 mm to the right border; the revision table sits top right.

### Drawing content, continued (v0.10) ✅

* **Hole callouts.** `sheet.Balloons.AddByTerminator(circle.Reference, x, y, 0, False)`, then `Callout = 1` and
  `BalloonText = "%HC"`: Solid Edge fills in the dimension style's HoleCallout format for the hole type
  (`BalloonDisplayedText` is empty when the circle is not a hole feature). Codes in the text: `%DI` ⌀, `%RT` line
  break, `%DG` °. `Move` does nothing on callouts; set `Leader = True` and `AddVertex(x, y, 0)`: the text starts at
  the vertex, vertically centred. Passing the DV element itself (not `.Reference`) puts it in view coordinates near
  the sheet origin. A blind tapped hole whose thread was "full" (`ThreadDepthMethod` 99) reads back a 2 mm thread
  ("M8 - 2 DEEP"); give the thread a finite depth.
* **Centre marks on a circle.** `sheet.CenterMarks.AddByCenter(circle.Reference, cx, cy, 0, True)`; the plain
  element fails.
* **Hole tables.** `draft.HoleTables2.Add("ISO", type)` (0 = the holes of a view, 1 = chosen holes), then
  `AddNewXYoriginEx(elem.Reference, keypoint)` (line start 0 / end 1, circle centre 0) **before**
  `AttachDrawingView(view)` (type 0; raises E_UNEXPECTED for type 1, not needed) or `AddHole(circle.Reference, 1)`,
  then `Update()`. `GetListOfSavedSettings(0, [])` → `('ANSI', 'ISO')`. Columns have `HeaderRowValue` (Hole, X, Y,
  Size); cells read like "20 mm"; the hole tags (1.1, ...) are balloons. `AnchorPoint` / `SetOrigin` as for parts
  lists.
* **Parts-list options.** `GetListOfSavedSettings` → ISO, ANSI, "ISO - New Sheets", "ANSI - New Sheets", Exploded.
  `ItemNumberStart` / `ItemNumberIncrement` then `Update()`; columns toggle with `Column.Show`. Balloons on
  another view: `pl.Active = True`, `draft.PartsLists.Add(view, "", 1, 0)` (balloons only), `pl.Update()`; this
  resets the numbering, so set it again. A failed `Add` that leaves a list behind takes the later auto balloons:
  delete it.
* **Aligned ("revolved") / section-only.** `cutting_plane.CreateView(1)` makes what Solid Edge calls a revolved
  section view: angled segments of the cutting line are rotated into the fold segment's plane (an aligned section;
  a plate cut along (0,60)-(60,60)-(105,15) gives a 127 mm wide section instead of the 107 mm projection). It is
  not a rotated-in-place section. `DrawingView.RevolvedSection` reads True. Section-only: `section_view.SectionOnly =
  True` then `Update()`.
* **Parts hidden in assembly views.** In a view with `ShowEdgesHiddenByOtherParts = False` (e.g. an iso view
  from `AddAssemblyView`), a part that **overlaps** another (a d10 pin in a d8 hole) loses almost all its edges:
  `view.ModelMembers` → the assembly member → `.ModelMembers` per part shows the pin with 0 lines and 1 ellipse;
  with the pin moved clear, 2 lines and 2 ellipses. Folded views from the front view had the property True and
  showed it. Not a bug in the view: fix the model's interference.
* **Broken-out sections.** `view.BrokenOutSectionProfiles.Add(view)`, draw on its `Profile` (`BeginEdit`,
  `Lines2d` in sheet coordinates joined with keypoint relations, `EndEdit`), set `Depth` (model m), `view.Update()`.
  Delete: put `bo.Profile` in `draft.SelectSet` and `Delete()` (adding the profile object itself: E_NOINTERFACE).

## Model images while minimized ✅

`View.SaveAsImage(path)` draws only what the window shows: while Solid Edge is minimized it returns a window-size
(tiny) image, and with an explicit width/height it renders only the triad. So `se_screenshot` (renderer `auto`)
renders the model itself when the viewport is not live:

* **Detecting it.** `View.GetCamera()` returns all zeros when there is no live viewport. Never pass that back to
  `SetCamera` (it succeeds and leaves a broken view); only restore a non-zero camera.
* **Triangles.** `Body.GetFacetData` fails with E_INVALIDARG for every argument layout tried from pywin32. A part's
  `SaveCopyAs("x.stl")` works: binary STL, in **inches** whatever the document units, so scale and offset it onto
  `Body.GetRange` (meters). Assemblies: export each part once and place it with the occurrence matrices
  (`Occurrence.GetMatrix`, column-major, applied innermost first; skip `Visible == False`).
* **Edges.** `Edge.GetStrokeData(tol, 0, [0.0], [0.0])` returns `(count, flat_points, params)` in meters: the true
  B-rep edges, drawn over the triangles where they aren't hidden.
* **Overwrite dialog.** `SaveCopyAs` onto an existing file pops "This file exists. Do you want to overwrite it?"
  and blocks COM until someone answers it. Export to a path that doesn't exist yet (`tempfile.mkdtemp()` +
  a file name), with `app.DisplayAlerts = False` around the call.
* **Export log.** An STL export also writes `<name>.log` next to the file (translation report: STL units inch,
  tolerance 0.05, binary). Remove the whole temp folder afterwards, not just the STL.
* **Bodies.** `Model.Body` raises E_FAIL for a model without a usable solid (seen in the JigSaw training
  assembly); skip it and keep the other models.
* **Edge cost.** Reading B-rep edges costs ~2 ms each over COM (`Edges.Item(i)` + `GetStrokeData`): 11k edges
  in the JigSaw took 25 s while its 23 STL exports took 3 s. Past a budget the server draws crease edges
  from the mesh instead (shared triangle edges whose normals differ by > 35°, plus open edges).
* **Hidden components.** An assembly saved with every occurrence `Visible = False` (and unloaded,
  `OccurrenceDocument` None) gives an empty window capture; the result says so.
* **Drawing.** Pure Pillow (no numpy): each triangle's depth plane is evaluated over its bounding box with
  `ImageMath.lambda_eval` on x/y ramp images, so a per-pixel depth buffer costs C speed. A painter's algorithm
  (sort by depth) is not enough: parts that touch or cross (a pin head on a plate) come out jagged.

## Selection & UI

```python
ss = app.ActiveSelectSet
for i in range(1, ss.Count + 1):
    print(ss.Item(i))
app.StartCommand(constant)       # SolidEdgeCommandConstants / PartCommandConstants – runs a UI command
view = app.ActiveWindow.View
view.Fit()
```
