<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Curve2d

## Curve2d

*dispinterface* · hidden · `{2BDDE510-531F-11CE-BD99-08003671F901}`

An object that passes through a series of points.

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
| `Length` | `Double` | read-only | Specifies the length of the referenced object. |
| `VertexCount` | `Long` | read-only | Returns the number of vertices in the referenced object. |
| `FitType` | [CurveFitTypeConstants](enums.md#curvefittypeconstants) | read/write | Sets and returns the way the referenced curve fits relative to its points. |
| `Closed` | `Boolean` | read-only | Returns True if the start and end points of the referenced object are coincident. |
| `Area` | `Double` | read-only | Returns the area of the referenced object. |
| `FitTolerance` | `Double` | read/write | Sets and returns the fit tolerance of the referenced Curve2d object. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `SegmentedStyleCount` | `Long` | read-only | Returns the number of segmented styles defined for the referenced graphic object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `Scale(Factor As Double)` | `void` | Scales the referenced object by a specified factor. |
| `Rotate(Angle As Double, x As Double, y As Double)` | `void` | Rotates the referenced object about the point specified by the angle in radians. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` | `Object` | Copies the referenced object to a specified location, creating a new instance of the object with the same property values as the original. |
| `Mirror(x1 As Double, y1 As Double, x2 As Double, y2 As Double, [BooleanCopyFlag As Variant])` | `Object` | Copies the referenced object about an axis. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `GetVertex(Index As Long, [out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the referenced object based on a specified index. |
| `SetVertex(Index As Long, x As Double, y As Double)` | `void` | Sets the coordinates of an existing vertex of the referenced object. |
| `AddVertex(x As Double, y As Double)` | `void` | Creates a vertex at the end of the object. |
| `RemoveVertex(Index As Long)` | `void` | Removes a vertex at a specified index, causing indices of following vertices to decrement by one. |
| `InsertVertex(Index As Long, x As Double, y As Double)` | `void` | Adds a vertex at a specified index causing indices of following vertices to increment by one. |
| `GetCentroid([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the centroid of the referenced object. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `SetKeyPoint(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the position for a specified key point. |
| `Extend(x As Double, y As Double, TargetObj As Object)` | `void` | Extends open graphic elements to a specified location. |
| `CornerTrim(xKeep As Double, yKeep As Double, TargetObj As Object, xTargetKeep As Double, yTargetKeep As Double)` | `void` | Trims or extends the referenced object and a target object to intersect. |
| `AddSegmentedStyle(x1 As Double, y1 As Double, x2 As Double, y2 As Double, Style As Object)` | `void` | Defines a segment on a graphic object and assigns a linear style to that segment. |
| `GetSegmentedStyle(Index As Long, [out] x1 As Double*, [out] y1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Style As Object*)` | `void` | Returns the start point, end point, and linear style applied to a specified segment of a 2-D geometry object. |
| `SetSegmentedStyle(Index As Long, Style As Object)` | `void` | Applies a new linear style to a specified segment on a graphic object. |
| `RemoveSegmentedStyle(Index As Long)` | `void` | Removes the segmented style at the specified index on the graphic. |
| `RemoveAllSegmentedStyles()` | `void` | Removes all segments defined for the referenced graphic object. |
| `RemoveAllSegmentedStylesBetween(x1 As Double, y1 As Double, x2 As Double, y2 As Double)` *(hidden)* | `void` | No longer supported. |
