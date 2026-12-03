<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / BoltHoleCircle

## BoltHoleCircle

*dispinterface* · `{DE9693B0-7BAB-468D-9B0C-B94FB78DD4AE}`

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
| `TextScale` | `Double` | read/write | Sets and returns the text scale of the object. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `Style` | [DimStyle*](DimStyle.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `IsDefinedBy3Points` | `Boolean` | read-only |  |
| `IsAcceptableConnectElementOrMember(Object As Object)` | `Boolean` | read-only |  |
| `IsMember(Object As Object, [Object_Keypoint_Index As Variant])` | `Boolean` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Layer` | `String` | read/write |  |
| `IsDefinedBy2Points` | `Boolean` | read-only | Specifies whether BHC is defined by two points |
| `PMIName` | `String` | read/write | Get and set the name of reference PMI annotation object. |
| `HidePMI` | `Boolean` | read/write | Show or Hide the referenced PMI Bolt Hole Circle object. |
| `PMIPlane` | `Object` | read-only |  |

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
| `AddMember(Object As Object, Object_Keypoint_Index As Long)` | `void` |  |
| `RemoveMember(Object As Object, [Object_Keypoint_Index As Variant])` | `void` |  |
| `Circle2d([out] BHC_Circle2d_center_x As Double*, [out] BHC_Circle2d_center_y As Double*, [out] BHC_Circle2d_radius As Double*)` | `void` |  |
| `GetConnectElements3Objects([out] Object1 As Object*, [out] Object1_Keypoint_Index As Int*, [out] Object2 As Object*, [out] Object2_Keypoint_Index As Int*, [out] Object3 As Object*, [out] Object3_Keypoint_Index As Int*)` | `void` |  |
| `GetConnectElementsCenterRadius([out] CenterObject As Object*, [out] CenterObject_Keypoint_Index As Int*, [out] RadiusObject As Object*, [out] RadiusObject_Keypoint_Index As Int*)` | `void` |  |
| `Item(Index As Variant)` | `IUnknown` | The items in a collection. |
| `GetTrimArcEndPoints([out] x1 As Double*, [out] y1 As Double*, [out] z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] z2 As Double*)` | `void` | Returns the start and end points of arc which is trimmed out of BHC. |
| `SetTrimArcEndPoints(x1 As Double, y1 As Double, z1 As Double, x2 As Double, y2 As Double, z2 As Double)` | `void` | Sets the start and end points of arc which will be trimmed out of BHC. If both the points are same then BHC will be untrimmed to make it a full circle. |
