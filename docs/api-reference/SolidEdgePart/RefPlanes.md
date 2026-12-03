<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RefPlanes

## RefPlanes

*dispinterface* · `{9025F1C0-35F9-11CE-B307-0800363A1E02}`

A collection of RefPlane objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `FeatureGroups` | [FeatureGroups*](FeatureGroups.md) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [RefPlane*](RefPlane.md) | The items in a collection. |
| `AddParallelByDistance(ParentPlane As Object, Distance As Double, NormalSide As ReferenceElementConstants, [Pivot As Variant], [PivotOrigin As Variant], [Local As Variant], [FlipNormal As Variant])` | [RefPlane*](RefPlane.md) | Creates a RefPlane object that is parallet to another plane. |
| `AddAngularByAngle(ParentPlane As Object, Angle As Double, NormalSide As ReferenceElementConstants, Pivot As Object, PivotOrigin As ReferenceElementConstants, [Local As Variant])` | [RefPlane*](RefPlane.md) | Creates a reference plane at an angle to an existing reference plane or face and through an edge or an intersection of two faces. |
| `AddNormalToCurve(Curve As Object, PlanePoint As ReferenceElementConstants, OrientationPlaneOrPivot As Variant, PivotOrigin As ReferenceElementConstants, [Local As Variant], [ParentCurve As Variant])` | [RefPlane*](RefPlane.md) | Adds a reference plane that is normal to a specified curve. |
| `AddNormalToCurveAtDistance(Curve As Object, PlanePoint As ReferenceElementConstants, OrientationPlaneOrPivot As Variant, PivotOrigin As ReferenceElementConstants, Distance As Double, [Local As Variant], [ParentCurve As Variant])` | [RefPlane*](RefPlane.md) | Adds a reference plane that is normal to a specified curve at a specified distance from the curve. |
| `AddParallelByTangent(ParentPlane As Object, TangentFace As Object, TangentPositionFlag As KeyPointExtentConstants, [Pivot As Variant], [PivotOrigin As Variant], [Local As Variant])` | [RefPlane*](RefPlane.md) | Creates a reference plane that is parallel to another plane and tangent to a face or plane. |
| `AddBy3Points(NumEdges As Long, EdgeSet As SAFEARRAY(Object)*, KeyPointTypeConstants As SAFEARRAY(KeyPointType)*, [Local As Variant])` | [RefPlane*](RefPlane.md) | Adds a reference plane by 3 points. |
| `AddNormalToCurveAtArcLengthRatio(Curve As Object, OrientationPlane As Object, ArcLengthRatio As Double, XAxisRotation As Double, normalOrientation As ReferenceElementConstants, arcLengthRatioOrigin As ReferenceElementConstants, [Local As Variant], [ParentCurve As Variant])` | [RefPlane*](RefPlane.md) | Adds a reference plane normal to a curve at a specified arc length ratio. |
| `AddNormalToCurveAtDistanceAlongCurve(Curve As Object, OrientationPlane As Object, Distance As Double, XAxisRotation As Double, normalOrientation As ReferenceElementConstants, distanceOrigin As ReferenceElementConstants, [Local As Variant], [ParentCurve As Variant])` | [RefPlane*](RefPlane.md) | Adds a reference plane normal to a curve at a specified distance along the curve. |
| `AddNormalToCurveAtKeyPoint(Curve As Object, OrientationPlane As Object, KeyPoint As Object, KeyPointTypeConstant As KeyPointType, XAxisRotation As Double, normalOrientation As ReferenceElementConstants, selectedCurveEnd As ReferenceElementConstants, [Local As Variant], [ParentCurve As Variant])` | [RefPlane*](RefPlane.md) | Adds a reference plane normal to a curve at a specified keypoint. |
| `AddTangentToCylinderOrConeAtAngle(Face As Object, ParentPlane As Object, AngleOfRotation As Double, XAxisAngle As Double, ExtentSide As FeaturePropertyConstants, normalOrientation As ReferenceElementConstants, [Local As Variant])` | [RefPlane*](RefPlane.md) |  |
| `AddTangentToCylinderOrConeAtKeyPoint(Face As Object, ParentPlane As Object, KeyPoint As Object, KeyPointTypeConstant As KeyPointType, XAxisAngle As Double, ExtentSide As FeaturePropertyConstants, normalOrientation As ReferenceElementConstants, [Local As Variant])` | [RefPlane*](RefPlane.md) |  |
| `AddTangentToCurvedSurfaceAtKeyPoint(Face As Object, ParentPlane As Object, KeyPoint As Object, KeyPointTypeConstant As KeyPointType, XAxisAngle As Double, normalOrientation As ReferenceElementConstants, [Local As Variant])` | [RefPlane*](RefPlane.md) |  |
| `AddMidPlane(ParentPlane As Object, ParallelPlane As Object, Pivot As Object, PivotOrigin As ReferenceElementConstants, Local As Boolean, FlipNormal As Boolean)` | [RefPlane*](RefPlane.md) |  |
