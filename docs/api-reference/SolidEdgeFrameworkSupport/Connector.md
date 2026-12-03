<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Connector

## Connector

*dispinterface* · `{9C470E2F-5274-4B46-8D2A-5DEB082D8CFC}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `Style` | [DimStyle*](DimStyle.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `TextScale` | `Double` | read/write | Sets and returns the text scale of the object. |
| `Layer` | `String` | read/write |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As HandleType*)` | `void` | Returns information about a specified key point. |
| `GetConnectorType([out] ConnectorType As ConnectorTypeConstants*)` | `void` |  |
| `SetConnectorType(ConnectorType As ConnectorTypeConstants)` | `void` |  |
| `GetStartElement([out] StartObj As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] StartKeyPointIndex As Int*)` | `void` |  |
| `SetStartElement(StartObj As Object, x As Double, y As Double, z As Double, StartKeyPointIndex As Int)` | `void` |  |
| `GetEndElement([out] EndObj As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] EndKeyPointIndex As Int*)` | `void` |  |
| `SetEndElement(EndObj As Object, x As Double, y As Double, z As Double, EndKeyPointIndex As Int)` | `void` |  |
| `GetCenterElement([out] CenterObj As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] CenterKeyPointIndex As Int*)` | `void` |  |
| `SetCenterElement(CenterObj As Object, x As Double, y As Double, z As Double, CenterKeyPointIndex As Int)` | `void` |  |
| `GetStartPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` |  |
| `SetStartPoint(x As Double, y As Double, z As Double)` | `void` |  |
| `GetEndPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` |  |
| `SetEndPoint(x As Double, y As Double, z As Double)` | `void` |  |
| `GetStartTerminatorType([out] StartTermType As DimTermTypeConstants*)` | `void` |  |
| `SetStartTerminatorType(StartTermType As DimTermTypeConstants)` | `void` |  |
| `GetEndTerminatorType([out] EndTermType As DimTermTypeConstants*)` | `void` |  |
| `SetEndTerminatorType(EndTermType As DimTermTypeConstants)` | `void` |  |
| `GetFlipState([out] FlipState As Boolean*)` | `void` |  |
| `SetFlipState(FlipState As Boolean)` | `void` |  |
| `GetJumpRadius([out] JumpRadius As Double*)` | `void` |  |
| `SetJumpRadius(JumpRadius As Double)` | `void` |  |
| `PromoteToCurrentVersion()` | `void` | Promotes connector to the latest version behavior, the same as if placing a new object. |
