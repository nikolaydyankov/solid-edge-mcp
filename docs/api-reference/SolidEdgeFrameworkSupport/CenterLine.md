<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / CenterLine

## CenterLine

*dispinterface* · `{7D915050-F4A6-11CE-A941-080036373002}`

A linear element that delineates the center of a nonlinear object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Style` | [DimStyle*](DimStyle.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `Plane` | `Object` | read-only | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `CenterLineType` | [DimCenterlineTypeConstants](enums.md#dimcenterlinetypeconstants) | read/write | Sets and returns the centerline type name for the referenced object. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `Layer` | `String` | read/write |  |
| `PMIName` | `String` | read/write | Get and set the name of reference PMI annotation object. |
| `HidePMI` | `Boolean` | read/write | Show or Hide the referenced PMI Center Line object. |
| `PMIPlane` | `Object` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetStart(StartObj As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | `void` | Relocates the start of the referenced CenterLine object. |
| `GetStart([out] StartObj As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] keyPoint As Boolean*)` | `void` | Returns the object and a point on that object at which the Referenced CenterLine object starts. |
| `SetStartPoint(x As Double, y As Double, z As Double)` | `void` | Relocates the starting point of the referenced object. |
| `GetStartPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the coordinates of the start point for the referenced object. |
| `SetEnd(ConnectObject As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | `void` | Relocates the end of the referenced CenterLine object. |
| `GetEnd([out] ConnectObject As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] keyPoint As Boolean*)` | `void` | Returns the object and a point on that object at which the Referenced CenterLine object terminates. |
| `SetEndPoint(x As Double, y As Double, z As Double)` | `void` | Sets the x and y values of the end point for the referenced object. |
| `GetEndPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the coordinates of the end point of the referenced object. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `Scale(Factor As Double)` | `void` | Scales the referenced object by a specified factor. |
| `Rotate(Angle As Double, x As Double, y As Double)` | `void` | Rotates the referenced object about the point specified by the angle in radians. |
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
| `ConnectObjects([out] ConnectObject1 As Object*, [out] ConnectObject2 As Object*)` | `void` |  |
| `SetCenter(CenterObj As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | `void` | Relocates the center of the referenced Arc CenterLine object. |
| `GetCenter([out] CenterObj As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] keyPoint As Boolean*)` | `void` | Returns the object and a point on that object at which the Referenced Arc CenterLine object have center. |
| `SetCenterPoint(x As Double, y As Double, z As Double)` | `void` | Relocates the center point of the specified object. |
| `GetCenterPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the point that is the center of the referenced object. |
