<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / _IBspCurve2dAuto

## _IBspCurve2dAuto

*interface* · hidden · `{6AB895A0-06A9-11CE-976E-08003601E26D}`

A multi-curved object that contains poles and transition points.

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
| `Order` *(hidden)* | `Long` | read-only | Returns the order of the curve for the referenced object. |
| `Length` | `Double` | read-only | Specifies the length of the referenced object. |
| `Form` *(hidden)* | [Geom2dFormConstants](enums.md#geom2dformconstants) | read-only | Returns the closure state of the referenced object. |
| `Scope` *(hidden)* | [Geom2dScopeConstants](enums.md#geom2dscopeconstants) | read-only | Returns a constant that indicates the planarity, colinearity, or degeneracy for the referenced object. |
| `PoleCount` | `Long` | read-only | Returns the number of poles contained in the referenced BSplineCurve2d object. |
| `NodeCount` | `Long` | read-only | Returns the number of points on the referenced BSplineCurve2d object. |
| `Area` | `Double` | read-only | Returns the area of the referenced object. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `SegmentedStyleCount` | `Long` | read-only | Returns the number of segmented styles defined for the referenced graphic object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `ShowCurvatureComb` | `Boolean` | read/write |  |
| `ShowControlPolygon` | `Boolean` | read/write |  |
| `Flexible` | `Boolean` | read/write |  |
| `ShapeEdit` | `Boolean` | read/write |  |
| `Derived` | `Boolean` | read-only |  |
| `IsTangentiallyClosedCurve` | `Boolean` | read/write | Create a tangentially closed curve, or see if the curve is closed. |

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
| `GetPole(Index As Long, [out] x As Double*, [out] y As Double*)` | `void` | Returns the x and y values of a pole on the referenced BSplineCurve at a specified index. |
| `SetPole(Index As Long, x As Double, y As Double)` | `void` | Relocates one of the points that define the control polygon of the referenced BSplineCurve2d object. |
| `GetNode(Index As Long, [out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of a specified node on the referenced BSplineCurve2d object. |
| `SetNode(Index As Long, x As Double, y As Double)` | `void` | Relocates an existing node on a BSplineCurve2d object. |
| `DeleteNode(Index As Long)` | `void` | Removes a specified node from a BSplineCurve2d object. |
| `InsertNode(Index As Long, x As Double, y As Double)` *(hidden)* | `void` | Places a node at a specified coordinate on the referenced BSplineCurve2d object. |
| `GetNearestNode(x As Double, y As Double)` | `Long` | Returns the index of the node point that is closest to the specified coordinates on the referenced BSplineCurve2d object. |
| `GetCentroid([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the centroid of the referenced object. |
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
| `GetClosestPoint(x As Double, y As Double, [[out] Point As Variant*], [[out] Parameter As Variant*])` | `void` |  |
| `InsertNodeAtPoint(x As Double, y As Double, [[out] InsertedNodeIndex As Variant*])` | `void` |  |
| `GetParameterRange([out] Start As Double*, [out] End As Double*)` | `void` |  |
| `Reparameterize()` | `void` |  |
| `Evaluate(Parameter As Double, [[out] Point As Variant*], [[out] FirstDerivative As Variant*], [[out] SecondDerivative As Variant*], [[out] Curvature As Variant*])` | `void` |  |
| `GetData([[out] NumberOfNodes As Variant*], [[out] Nodes As Variant*], [[out] NumberOfPoles As Variant*], [[out] Poles As Variant*], [[out] Knots As Variant*], [[out] Rational As Variant*], [[out] Weights As Variant*], [[out] Degree As Variant*], [[out] Form As Variant*], [[out] Scope As Variant*])` | `void` |  |
| `SetDegree(Degree As Long)` | `void` |  |
| `Simplify(Tolerance As Double)` | `void` |  |
| `SplitAtPoint(x As Double, y As Double, [[out] OtherSplitElement As Variant*])` | `void` |  |
| `SplitAtPoints(x1 As Double, y1 As Double, x2 As Double, y2 As Double, [[out] SplitElement1 As Variant*], [[out] SplitElement2 As Variant*])` | `void` |  |
