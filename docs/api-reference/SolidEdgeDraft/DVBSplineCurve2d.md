<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DVBSplineCurve2d

## DVBSplineCurve2d

*dispinterface* · `{7A0E7BF4-3024-11D4-AB5C-00C04F72E275}`

A part or assembly derived b-spline curve in the DrawingView.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Relationships` | [Relationships2d*](../SolidEdgeFrameworkSupport/Relationships2d.md) | read-only | Returns a collection of objects that are related to the referenced graphic object. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `DrawingView` | [DrawingView*](DrawingView.md) | read-only | Returns the DrawingView for this object. |
| `ModelMember` | [ModelMember*](ModelMember.md) | read-only | Returns the ModelMember for this object. |
| `EdgeType` | [GraphicMemberEdgeTypeConstants](enums.md#graphicmemberedgetypeconstants) | read-only | Returns the EdgeType for this object. |
| `Reference` | [Reference*](../SolidEdgeFramework/Reference.md) | read-only | Returns a Reference object for this object. |
| `ShowHideEdgeOverride([segmentIndex As Variant])` | [DVShowHideEdgeOverrideType](DVShowHideEdgeOverrideType.md) | read/write | Gets or sets a show/hide override on an edge or segment. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `Order` | `Long` | read-only | Returns the order of the curve for the referenced object. |
| `Length` | `Double` | read-only | Specifies the length of the referenced object. |
| `Form` | [Geom2dFormConstants](../SolidEdgeFrameworkSupport/enums.md#geom2dformconstants) | read-only | Returns the closure state of the referenced object. |
| `Scope` | [Geom2dScopeConstants](../SolidEdgeFrameworkSupport/enums.md#geom2dscopeconstants) | read-only | Returns a constant that indicates the planarity, colinearity, or degeneracy for the referenced object. |
| `PoleCount` | `Long` | read-only | Returns the number of poles contained in the referenced BSplineCurve2d object. |
| `NodeCount` | `Long` | read-only | Returns the number of points on the referenced BSplineCurve2d object. |
| `Area` | `Double` | read-only | Returns the area of the referenced object. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `SegmentedStyleCount` | `Long` | read-only | Returns the number of segmented styles defined for the referenced graphic object. |
| `ModelWelds` | [ModelWelds*](ModelWelds.md) | read-only | Returns the ModelWelds collection object. |
| `BendAngle` | `Double` | read-only | Returns the bend angle from the underlying sheet metal model. |
| `BendRadius` | `Double` | read-only | Returns the bend radius from the underlying sheet metal model. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetReferenceKey([out] FullName As String*, [out] ReferenceKey As SAFEARRAY(Byte)*, [out] KeySize As Long*)` | `void` | Returns a reference key for the edge in the model. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `GetPole(Index As Long, [out] x As Double*, [out] y As Double*)` | `void` | Returns the x and y values of a pole on the referenced BSplineCurve at a specified index. |
| `GetNode(Index As Long, [out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of a specified node on the referenced BSplineCurve2d object. |
| `GetNearestNode(x As Double, y As Double)` | `Long` | Returns the index of the node point that is closest to the specified coordinates on the referenced BSplineCurve2d object. |
| `GetCentroid([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the centroid of the referenced object. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `GetSegmentedStyle(Index As Long, [out] x1 As Double*, [out] y1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] style As Object*)` | `void` | Returns the start point, end point, and linear style applied to a specified segment of a 2-D geometry object. |
