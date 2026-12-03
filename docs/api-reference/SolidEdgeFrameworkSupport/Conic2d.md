<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Conic2d

## Conic2d

*dispinterface* · `{44C165A7-CAC7-40D9-83AC-F8E7AD0D0B9D}`

A Conic2d graphic object drawn on a sheet or profile.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Style` | [GeometryStyle2d*](GeometryStyle2d.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `Relationships` | [Relationships2d*](Relationships2d.md) | read-only | Returns a collection of objects that are related to the referenced graphic object. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `SegmentedStyleCount` | `Long` | read-only | Returns the number of segmented styles defined for the referenced graphic object. |
| `RhoValue` | `Double` | read/write | Returns or Set the rhoValue for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `Scale(Factor As Double)` | `void` | Scales the referenced object by a specified factor. |
| `Rotate(Angle As Double, x As Double, y As Double)` | `void` | Rotates the referenced object about the point specified by the angle in radians. |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` | `Object` | Copies the referenced object to a specified location, creating a new instance of the object with the same property values as the original. |
| `Mirror(x1 As Double, y1 As Double, x2 As Double, y2 As Double, [BooleanCopyFlag As Variant])` | `Object` | Copies the referenced object about an axis. |
| `SplitAtPoint(x As Double, y As Double, [[out] OtherSplitElement As Variant*])` | `void` |  |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `AddSegmentedStyle(x1 As Double, y1 As Double, x2 As Double, y2 As Double, Style As Object)` | `void` | Defines a segment on a graphic object and assigns a linear style to that segment. |
| `GetSegmentedStyle(Index As Long, [out] x1 As Double*, [out] y1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Style As Object*)` | `void` | Returns the start point, end point, and linear style applied to a specified segment of a 2-D geometry object. |
| `SetSegmentedStyle(Index As Long, Style As Object)` | `void` | Applies a new linear style to a specified segment on a graphic object. |
| `RemoveSegmentedStyle(Index As Long)` | `void` | Removes the segmented style at the specified index on the graphic. |
| `RemoveAllSegmentedStyles()` | `void` | Removes all segments defined for the referenced graphic object. |
| `RemoveAllSegmentedStylesBetween(x1 As Double, y1 As Double, x2 As Double, y2 As Double)` *(hidden)* | `void` | No longer supported. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `Trim(x As Double, y As Double, CutObj1 As Object, [CutObj2 As Variant])` | `void` | Deletes sections of geometry that intersect other objects. |
| `GetStartPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the start point for the referenced object. |
| `SetStartPoint(x As Double, y As Double)` | `void` | Relocates the starting point of the referenced object. |
| `GetEndPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the end point of the referenced object. |
| `SetEndPoint(x As Double, y As Double)` | `void` | Sets the x and y values of the end point for the referenced object. |
| `GetControlPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the control point for the referenced object. |
| `SetControlPoint(x As Double, y As Double)` | `void` | Set the coordinates of the control point for the referenced object. |
