<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AsmRefPlanes

## AsmRefPlanes

*dispinterface* · `{AA0C3293-667E-11D3-AED8-00500471C49E}`

A collection of Assembly RefPlane objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Visible` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AsmRefPlane*](AsmRefPlane.md) | The items in a collection. |
| `AddParallelByDistance(ParentPlane As Object, Distance As Double, [NormalSide As Variant], [Pivot As Variant], [PivotOrigin As Variant], [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Creates a global reference plane that is parallel to another plane. Local argument is ignored. |
| `AddAngularByAngle(ParentPlane As Object, Angle As Double, Pivot As Object, PivotOrigin As ReferenceElementConstants, [NormalSide As Variant], [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Creates a global reference plane at an angle to an existing reference plane or face and through an edge or an intersection of two faces. Local argument is ignored. |
| `AddBy3Points(RootPoint As Object, SecondXAxisPoint As Object, ThirdPoint As Object)` | [AsmRefPlane*](AsmRefPlane.md) | Adds a global reference plane by 3 points. |
| `AddNormalToCurveAtDistanceAlongCurve(Parent As Object, OrientationPlane As Object, Distance As Double, XAxisRotation As Double, normalOrientation As ReferenceElementConstants, distanceOrigin As ReferenceElementConstants)` | [AsmRefPlane*](AsmRefPlane.md) | Adds a global reference plane normal to a curve at a specified distance along the curve. |
| `AddNormalToCurveAtArcLengthRatio(Parent As Object, OrientationPlane As Object, ArcLengthRatio As Double, XAxisRotation As Double, normalOrientation As ReferenceElementConstants, arcLengthRatioOrigin As ReferenceElementConstants)` | [AsmRefPlane*](AsmRefPlane.md) | Adds a global reference plane normal to a curve at the specified arc length ratio. |
| `AddNormalToCurveAtKeyPoint(Parent As Object, OrientationPlane As Object, Keypoint As Object, XAxisRotation As Double, normalOrientation As ReferenceElementConstants, selectedCurveEnd As ReferenceElementConstants)` | [AsmRefPlane*](AsmRefPlane.md) | Adds a global reference plane normal to a curve at the specified keypoint. |
| `AddTangentToCylinderOrConeAtAngleEx(Face As Object, ParentPlane As Object, AngleOfRotation As Double, XAxisAngle As Double, ExtentSide As FeaturePropertyConstants, normalOrientation As ReferenceElementConstants, [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Adds a reference plane tangent to a cylinder or cone at the specified angle. |
| `AddTangentToCylinderOrConeAtKeyPointEx(Face As Object, ParentPlane As Object, Keypoint As Object, KeyPointTypeConstant As KeyPointType, XAxisAngle As Double, ExtentSide As FeaturePropertyConstants, normalOrientation As ReferenceElementConstants, [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Adds a reference plane tangent to a cylinder or cone at the specified keypoint. |
| `AddTangentToCurvedSurfaceAtKeyPointEx(Face As Object, ParentPlane As Object, Keypoint As Object, KeyPointTypeConstant As KeyPointType, XAxisAngle As Double, normalOrientation As ReferenceElementConstants, [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Adds a reference plane tangent to a curved surface at the specified keypoint. |
| `AddParallelByDistanceEx(ParentPlane As Object, Distance As Double, [NormalSide As Variant], [Pivot As Variant], [PivotOrigin As Variant], [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Adds a reference plane that is parallel to another plane. |
| `AddAngularByAngleEx(ParentPlane As Object, Angle As Double, Pivot As Object, PivotOrigin As ReferenceElementConstants, [NormalSide As Variant], [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Adds a reference plane at an angle to an existing reference plane or face and through an edge or an intersection of two faces. |
| `AddBy3PointsEx(RootPoint As Object, SecondXAxisPoint As Object, ThirdPoint As Object, [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Adds a reference plane by 3 points. |
| `AddNormalToCurveAtDistanceAlongCurveEx(Parent As Object, OrientationPlane As Object, Distance As Double, XAxisRotation As Double, normalOrientation As ReferenceElementConstants, distanceOrigin As ReferenceElementConstants, [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Adds a reference plane normal to a curve at a specified distance along the curve. |
| `AddNormalToCurveAtArcLengthRatioEx(Parent As Object, OrientationPlane As Object, ArcLengthRatio As Double, XAxisRotation As Double, normalOrientation As ReferenceElementConstants, arcLengthRatioOrigin As ReferenceElementConstants, [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Adds a reference plane normal to a curve at the specified arc length ratio. |
| `AddNormalToCurveAtKeyPointEx(Parent As Object, OrientationPlane As Object, Keypoint As Object, XAxisRotation As Double, normalOrientation As ReferenceElementConstants, selectedCurveEnd As ReferenceElementConstants, [Local As Variant])` | [AsmRefPlane*](AsmRefPlane.md) | Adds a reference plane normal to a curve at the specified keypoint. |
