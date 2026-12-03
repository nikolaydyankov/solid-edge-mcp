<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Relations3d

## Relations3d

*dispinterface* · `{E0046380-54C4-11CE-951A-08003601BE52}`

A collection of relationships for parts and subassemblies that are contained in the referenced assembly.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `AddGround(Occurrence As Occurrence*)` | `Object` | Places the referenced part in a grounded position in the assembly. |
| `AddPlanar(Plane1 As Object, Plane2 As Object, NormalsAligned As Boolean, ConstrainingPoint1 As SAFEARRAY(Double)*, ConstrainingPoint2 As SAFEARRAY(Double)*)` | [PlanarRelation3d*](PlanarRelation3d.md) | Adds a planar relationship. |
| `AddAxial(Axis1 As Object, Axis2 As Object, NormalsAligned As Boolean)` | [AxialRelation3d*](AxialRelation3d.md) | Adds an axial relationship. |
| `AddPoint(PointGeometry As Object, PointKeyPoint As Relation3dGeometryConstants, ConnectGeometry As Object, [ConnectKeyPoint As Variant])` | [PointRelation3d*](PointRelation3d.md) | Adds a point relationship. |
| `AddAngular(Element1 As Object, Element2 As Object, ReverseElement1Direction As Boolean, ReverseElement2Direction As Boolean, MeasureElement1 As Object, MeasureElement2 As Object, Angle As Double, MeasureToPositiveSide As Boolean, MeasureFromPositiveSide As Boolean, MeasureCCW As Boolean)` | [AngularRelation3d*](AngularRelation3d.md) | Adds an Angular relationship. |
| `AddPointWithInferredGeometry(PointGeometry As Object, SketchPoint As Object)` | [PointRelation3d*](PointRelation3d.md) | Adds a point relationship with inferred Geometry. |
| `AddAxialWithParallelOffset(Axis1 As Object, Axis2 As Object, FixedOffset As Boolean, Offset As Double)` | [AxialRelation3d*](AxialRelation3d.md) | Adds an axial relationship with parallel offset. |
| `AddTangent(Element1 As Object, Element2 As Object, ConstrainingPoint1 As SAFEARRAY(Double)*, ConstrainingPoint2 As SAFEARRAY(Double)*, Offset As Double, IsHalfSpacePositive As Boolean)` | [TangentRelation3d*](TangentRelation3d.md) |  |
| `AddGear(Element1 As Object, Element2 As Object, GearType As Relation3dGearTypeConstants, RatioType As Relation3dGearRatioTypeConstants, GearRatio1 As Double, GearRatio2 As Double, Flip As Boolean)` | [GearRelation3d*](GearRelation3d.md) |  |
| `AddCenterPlane(PlacementElement1 As Object, PlacementElement2 As Object, TargetElement1 As Object, TargetElement2 As Object, PlacementConstrainingPoint1 As SAFEARRAY(Double)*, PlacementConstrainingPoint2 As SAFEARRAY(Double)*, TargetConstrainingPoint1 As SAFEARRAY(Double)*, TargetConstrainingPoint2 As SAFEARRAY(Double)*)` | [CenterPlaneRelation3d*](CenterPlaneRelation3d.md) | Adds a center-plane relationship. |
| `AddRigidSet(OccurrenceCount As Long, Occurrences As SAFEARRAY(IUnknown)*)` | [RigidSetRelation3d*](RigidSetRelation3d.md) | Adds an assembly rigid set relationship. |
| `AddPlanarCam(ConstrainingFollowerElement As Object, ConstrainingCamFaces As SAFEARRAY(IUnknown)*)` | [CamFollowerRelation3d*](CamFollowerRelation3d.md) | Adds an assembly planar camrelationship. |
| `AddBarrelCam(ConstrainingFollowerElement As Object, ConstrainingCamEdges As SAFEARRAY(IUnknown)*)` | [CamFollowerRelation3d*](CamFollowerRelation3d.md) | Adds an assembly Barrel cam relationship. |
| `AddPath(ConstrainingFollowerElement As Object, ConstrainingCamEdges As SAFEARRAY(IUnknown)*)` | [PathRelation3d*](PathRelation3d.md) | Adds an assembly Path relationship. |
| `AddCoordinateSystem(pCoordSystem1 As Object, pCoordSystem2 As Object)` | [CoordinateSystemRelation3d*](CoordinateSystemRelation3d.md) | Adds an assembly Coordinate System relationship. |
