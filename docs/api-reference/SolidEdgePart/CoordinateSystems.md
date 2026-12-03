<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CoordinateSystems

## CoordinateSystems

*dispinterface* · `{A71C54F3-F998-11D2-BEE5-080036B4D502}`

Represents a collection of CoordinateSystem objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [CoordinateSystem*](CoordinateSystem.md) | The items in a collection. |
| `Add([XOffset As Variant], [YOffset As Variant], [ZOffset As Variant], [XRotation As Variant], [YRotation As Variant], [ZRotation As Variant], [RotateRelativeToParent As Variant])` | [CoordinateSystem*](CoordinateSystem.md) | Adds an occurrence of the referenced object. |
| `AddByGeometry(FirstAxisType As CoordinateSystemFeatureConstants, FirstAxisEdgeOrFaceProxy As Object, FirstAxisDirection As FeaturePropertyConstants, SecondAxisType As CoordinateSystemFeatureConstants, SecondAxisEdgeOrFaceProxy As Object, SecondAxisDirection As FeaturePropertyConstants, [AnyEdgeToDefineOrigin As Object], [KeyPointFlags As KeyPointType], [XOffset As Variant], [YOffset As Variant], [ZOffset As Variant])` | [CoordinateSystem*](CoordinateSystem.md) | Adds a geometry based coordinate system |
| `AddRelativeToCoordinateSystem(RelativeToCoordSystem As CoordinateSystem*, [AnyEdgeToDefineOrigin As Object], [KeyPointFlags As KeyPointType], [XOffset As Variant], [YOffset As Variant], [ZOffset As Variant], [XRotation As Variant], [YRotation As Variant], [ZRotation As Variant])` | [CoordinateSystem*](CoordinateSystem.md) | Creates a Coordinate System which is relative to other CoordinateSystem. |
| `AddByMatrix(Matrix As SAFEARRAY(Double)*)` | [CoordinateSystem*](CoordinateSystem.md) | Adds a coordinate system based on a 4x4 matrix of values. |
