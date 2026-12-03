<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / _IEllipArc2dAuto

## _IEllipArc2dAuto

*interface* · hidden · `{81C8B940-1D6D-11CE-976E-08003601E26D}`

An asymmetrical arc graphic object drawn on a sheet or a profile.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Style` | [GeometryStyle2d](GeometryStyle2d.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `Relationships` | [Relationships2d](Relationships2d.md) | read-only | Returns a collection of objects that are related to the referenced graphic object. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Application` | [Application](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant], Lcid As Long)` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `MajorRadius` | `Double` | read/write | Sets and returns the radius of the major axis for the referenced object. |
| `MinorRadius` | `Double` | read/write | Sets and returns the radius of the minor axis for the referenced object. |
| `Orientation` | [Geom2dOrientationConstants](enums.md#geom2dorientationconstants) | read/write | Sets and returns the direction in which an arc or elliptical arc is drawn. |
| `StartAngle` | `Double` | read/write | Sets and returns the angle, in radians, at which the arc begins along a circle or ellipse with regard to the major axis. |
| `SweepAngle` | `Double` | read/write | Sets and returns the angle, in radians, at which the arc ends along a circle or ellipse with regard to the major axis of the referenced object. |
| `RotationAngle` | `Double` | read/write | Sets and returns the angle, in radians, at which the object is rotated along its major axis. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `SegmentedStyleCount` | `Long` | read-only | Returns the number of segmented styles defined for the referenced graphic object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `ShowCurvatureComb` | `Boolean` | read/write |  |
| `Length` | `Double` | read-only | Specifies the length of the referenced object. |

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
| `GetStartPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the start point for the referenced object. |
| `SetStartPoint(x As Double, y As Double)` | `void` | Relocates the starting point of the referenced object. |
| `GetEndPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the end point of the referenced object. |
| `SetEndPoint(x As Double, y As Double)` | `void` | Sets the x and y values of the end point for the referenced object. |
| `GetCenterPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the point that is the center of the referenced object. |
| `SetCenterPoint(x As Double, y As Double)` | `void` | Relocates the center point of the specified object. |
| `GetMajorAxis([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the major axis vector for the referenced object. |
| `SetMajorAxis(x As Double, y As Double)` | `void` | Sets the x and y values of the major axis vector for the referenced object. |
| `GetMinorAxis([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the minor axis vector on the object. |
| `SetMinorAxis(x As Double, y As Double)` | `void` | Sets the x and y values of the minor axis vector for the referenced object. |
| `Trim(x As Double, y As Double, CutObj1 As Object, [CutObj2 As Variant])` | `void` | Deletes sections of geometry that intersect other objects. |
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
| `SplitAtPoint(x As Double, y As Double, [[out] OtherSplitElement As Variant*])` | `void` |  |
