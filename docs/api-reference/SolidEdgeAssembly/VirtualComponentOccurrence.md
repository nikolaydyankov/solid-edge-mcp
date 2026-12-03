<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / VirtualComponentOccurrence

## VirtualComponentOccurrence

*dispinterface* · `{BA37A3D7-D66A-41B7-8CCD-265F18430739}`

A virtual component occurrence object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only |  |
| `Name` | `String` | read-only |  |
| `VirtualComponent` | [VirtualComponent*](VirtualComponent.md) | read-only |  |
| `IsPositioned` | `Boolean` | read-only |  |
| `IsPreDefined` | `Boolean` | read-only |  |
| `Angle` | `Double` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
| `MoveTo(VirtualComponent As VirtualComponent*)` | `void` |  |
| `IsMaster([out] IsMaster As Boolean*, [[out] ppMasterOccurrence As Variant*])` *(hidden)* | `void` |  |
| `ReplaceComponent(FileName As String, ReplaceAll As Boolean, [[out] ComponentStatusConstants As Variant*])` | `void` |  |
| `PositionComponent(pProfile As Object, x As Double, y As Double, [Angle As Variant], [[out] ComponentStatusConstants As Variant*])` | `void` |  |
| `SetViewDefinition(PublishOn As VirtualComponentPublishConstants, [SketchName As Variant])` | `void` |  |
| `GetViewDefinition([out] PublishOn As VirtualComponentPublishConstants*, [[out] SketchName As Variant*])` | `void` |  |
| `SetOrigin(x As Double, y As Double)` | `void` |  |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` |  |
| `SetOriginByKeypoints(Object1 As Object, KeyPointTypeConstant1 As KeyPointType, Object2 As Object, KeyPointTypeConstant2 As KeyPointType)` | `void` |  |
| `GetOriginByKeypoints([out] Object1 As Object*, [out] KeyPointTypeConstant1 As KeyPointType*, [out] Object2 As Object*, [out] KeyPointTypeConstant2 As KeyPointType*)` | `void` |  |
| `Show()` | `void` |  |
| `ShowAll()` | `void` |  |
| `Hide()` | `void` |  |
| `HideAll()` | `void` |  |
| `IsVisible()` | `Boolean` |  |
| `IsSource([out] IsSource As Boolean*, [[out] ppSourceOccurrence As Variant*])` | `void` |  |
