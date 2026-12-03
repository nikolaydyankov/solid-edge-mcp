<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / CenterMark

## CenterMark

*dispinterface* · `{7D915053-F4A6-11CE-A941-080036373002}`

Consists of two perpendicular linear elements that form a crosshair pattern at the center point of a curved element.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Style` | [DimStyle*](DimStyle.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `Plane` | `Object` | read-only | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Axis` | `Object` | read-only | Sets and returns the object used as the axis for the referenced object. It must be a line. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `ConnectObject` | `Object` | read-only |  |
| `TwoPoint` | `Boolean` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `TextScale` | `Double` | read/write | Sets and returns the text scale of the object. |
| `Layer` | `String` | read/write |  |
| `PMIName` | `String` | read/write | Get and set the name of reference PMI annotation object. |
| `HidePMI` | `Boolean` | read/write | Show or Hide the referenced PMI Center Mark object. |
| `PMIPlane` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetCenter(CenterObj As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | `void` | Specifies a new location for a CenterMark or DatumPoint object. |
| `GetCenter([out] CenterObj As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] keyPoint As Boolean*)` | `void` | For DatumPoints, returns the center point coordinate.  For CenterMarks, returns the object and coordinates of the object in which the CenterMark was place. |
| `SetCenterPoint(x As Double, y As Double, z As Double)` | `void` | Relocates the center point of the specified object. |
| `GetCenterPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the point that is the center of the referenced object. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `Scale(Factor As Double)` *(hidden)* | `void` | Scales the referenced object by a specified factor. |
| `Rotate(Angle As Double, x As Double, y As Double)` *(hidden)* | `void` | Rotates the referenced object about the point specified by the angle in radians. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` *(hidden)* | `Object` | Copies the referenced object to a specified location, creating a new instance of the object with the same property values as the original. |
| `Mirror(x1 As Double, y1 As Double, x2 As Double, y2 As Double, [BooleanCopyFlag As Variant])` *(hidden)* | `Object` | Copies the referenced object about an axis. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `SetKeyPoint(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the position for a specified key point. |
| `SetArcCenter(CenterObj As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | `void` |  |
| `GetArcCenter([out] CenterObj As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] keyPoint As Boolean*)` | `void` |  |
| `SetArcCenterPoint(x As Double, y As Double, z As Double)` | `void` | Relocates the center point of the specified object. |
| `GetArcCenterPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the point that is the center of the referenced object. |
| `PromoteToCurrentVersion()` | `void` | Promotes center mark to the latest version behavior, the same as if placing a new object. |
