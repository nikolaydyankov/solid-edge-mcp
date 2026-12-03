<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / BoltHoleCircles

## BoltHoleCircles

*dispinterface* · `{9E54F91C-2A33-40F7-B1FA-0287623EB25C}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `AnnotInitData` | [AnnotInitData*](AnnotInitData.md) | read-only | Initialization data object used for creating a new Bolt Hole Circle using the AddBoltHoleCircle() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [BoltHoleCircle*](BoltHoleCircle.md) | The items in a collection. |
| `AddBoltHoleCircleBy3Points(Object1 As Object, Object1_Keypoint_Index As Long, Object2 As Object, Object2_Keypoint_Index As Long, Object3 As Object, Object3_Keypoint_Index As Long)` | [BoltHoleCircle*](BoltHoleCircle.md) |  |
| `AddBoltHoleCircleByCenterAndRadius(CenterObject As Object, CenterObject_KeyPointIndex As Long, RadiusObject As Object, RadiusObject_KeypointIndex As Long)` | [BoltHoleCircle*](BoltHoleCircle.md) |  |
| `AddBoltHoleCircleBy2Points(Object1 As Object, Object1_KeyPointIndex As Long, Object2 As Object, Object2_KeypointIndex As Long)` | [BoltHoleCircle*](BoltHoleCircle.md) | Creates a BHC object by two points. |
| `AddBoltHoleCircle(AnnotInitData As AnnotInitData*, bIsByCenterRadius As Long)` | [BoltHoleCircle*](BoltHoleCircle.md) | Creates a Bolt Hole Circle. For creating PMI Bolt Hole Circles a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of Bolt Hole Circle. |
