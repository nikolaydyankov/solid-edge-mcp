<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Relations2d

## Relations2d

*dispinterface* · `{1CB73369-A62A-11CE-B05B-08003601DD4B}`

A collection of Relation2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Relation2d*](Relation2d.md) | The items in a collection. |
| `AddHorizontalAlign(Object1 As Object, Index1 As Long, Object2 As Object, Index2 As Long, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a horizontal alignment relationship to a Relations2d collection. |
| `AddVerticalAlign(Object1 As Object, Index1 As Long, Object2 As Object, Index2 As Long, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a vertical alignment relationship to a Relations2d collection. |
| `AddConcentric(Object1 As Object, Object2 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a concentric relationship to a Relations2d collection. |
| `AddFix(Object As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a fix relationship to a Relations2d collection. |
| `AddKeypointFix(Object As Object, Index As Long, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a Fix relationship (called a Lock relationship in the Solid Edge user interface) to a keypoint of an object.  A Fix relationship eliminates two degrees of freedom when placed on a keypoint of a geometric element. |
| `AddHorizontal(Object As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a horizontal relationship to a Relations2d collection. |
| `AddVertical(Object As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a vertical relationship to a Relations2d collection. |
| `AddParallel(Object1 As Object, Object2 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a parallel relationship to a Relations2d collection. |
| `AddPerpendicular(Object1 As Object, Object2 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a perpendicular relationship to a Relations2d collection. |
| `AddTangent(Object1 As Object, Object2 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a tangent relationship to a Relations2d collection. |
| `AddEqualDirection(Object1 As Object, Index1 As Long, Object2 As Object, Index2 As Long, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) |  |
| `AddTangentEqualCurvature(Object1 As Object, Index1 As Long, Object2 As Object, Index2 As Long, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) |  |
| `AddEqualDirectionEqualCurvature(Object1 As Object, Index1 As Long, Object2 As Object, Index2 As Long, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) |  |
| `AddTangentBetweenCompoundCurves(NumberElements1 As Long, Elements1 As SAFEARRAY(Object)*, NumberElements2 As Long, Elements2 As SAFEARRAY(Object)*, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) |  |
| `AddIntersection(Object1 As Object, Index As Long, Object2 As Object, Object3 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds an intersection relationship to a Relations2d collection. |
| `AddPointOn(Object1 As Object, Index As Long, Object2 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a point-on relationship to a Relations2d collection. |
| `AddPointOnCompoundCurve(Object1 As Object, Index As Long, NumberElements As Long, Elements As SAFEARRAY(Object)*, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) |  |
| `AddKeypoint(Object1 As Object, Index1 As Long, Object2 As Object, Index2 As Long, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a key point relationship to a Relations2d collection. |
| `AddSymmetric(pLine As Object, Object2 As Object, Object3 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a symmetric relationship to a Relations2d collection. |
| `AddEqual(Object1 As Object, Object2 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds an equal relationship to a Relations2d collection. |
| `AddSet(NumberElements As Long, Elements As SAFEARRAY(Object)*)` | [Relation2d*](Relation2d.md) | Adds a set relationship to a Relations2d collection. |
| `AddColinear(Object1 As Object, Object2 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a colinear relationship to a Relations2d collection. |
| `AddFillet(Object1 As Object, Index1 As Long, Arc As Object, arc_index As Long, Object2 As Object, Index2 As Long, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Creates a fillet relationship between an Arc2d object and the two objects it intersects. |
| `AddLink(Object1 As Object, Object2 As Object, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Adds a link relationship to a Relations2d collection. |
| `AddChamfer(Object1 As Object, Index1 As Long, Line As Object, line_index As Long, Object2 As Object, Index2 As Long, [guaranteed_ok As Variant])` | [Relation2d*](Relation2d.md) | Creates a chamfer relationship between a Line2d object and the two objects it intersects. |
| `AddAutoConstraints(dist_tol As Double, angle_tol As Double, NumElements As Long, Elements As SAFEARRAY(Object)*, NumCnstrTypes As Long, CnstrTypes As SAFEARRAY(Long)*, [out] NumCnstrs As Long*, [in,out] Cnstrs As SAFEARRAY(Object)*, [varXOriginUnk As Variant], [varYOriginUnk As Variant], [Xdim_pos_x As Variant], [Xdim_pos_y As Variant], [Ydim_pos_x As Variant], [Ydim_pos_y As Variant], [DimPlacementOptions As Variant], [LinearDimOptions As Variant], [PlaceRadiusDimOnCircle As Boolean], [PlaceRadiusDimOnArc As Boolean], [PlaceDistanceDimFromCircleCenter As Boolean])` | `void` |  |
