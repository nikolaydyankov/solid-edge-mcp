<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / _IDVEllipArc2dAuto

## _IDVEllipArc2dAuto

*interface* · hidden · `{6687BBD4-3021-11D4-AB5C-00C04F72E275}`

A part or assembly derived elliptical arc in the DrawingView.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Relationships` | [Relationships2d](../SolidEdgeFrameworkSupport/Relationships2d.md) | read-only | Returns a collection of objects that are related to the referenced graphic object. |
| `Application` | [Application](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Name([Recurse As Variant], Lcid As Long)` | `String` | read-only | Returns the name of the referenced object. |
| `DrawingView` | [DrawingView](DrawingView.md) | read-only | Returns the DrawingView for this object. |
| `ModelMember` | [ModelMember](ModelMember.md) | read-only | Returns the ModelMember for this object. |
| `EdgeType` | [GraphicMemberEdgeTypeConstants](enums.md#graphicmemberedgetypeconstants) | read-only | Returns the EdgeType for this object. |
| `Reference` | [Reference](../SolidEdgeFramework/Reference.md) | read-only | Returns a Reference object for this object. |
| `ShowHideEdgeOverride([segmentIndex As Variant])` | [DVShowHideEdgeOverrideType](DVShowHideEdgeOverrideType.md) | read/write | Gets or sets a show/hide override on an edge or segment. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `MajorRadius` | `Double` | read-only | Sets and returns the radius of the major axis for the referenced object. |
| `MinorRadius` | `Double` | read-only | Sets and returns the radius of the minor axis for the referenced object. |
| `Orientation` | [Geom2dOrientationConstants](../SolidEdgeFrameworkSupport/enums.md#geom2dorientationconstants) | read-only | Sets and returns the direction in which an arc or elliptical arc is drawn. |
| `StartAngle` | `Double` | read-only | Sets and returns the angle, in radians, at which the arc begins along a circle or ellipse with regard to the major axis. |
| `SweepAngle` | `Double` | read-only | Sets and returns the angle, in radians, at which the arc ends along a circle or ellipse with regard to the major axis of the referenced object. |
| `RotationAngle` | `Double` | read-only | Sets and returns the angle, in radians, at which the object is rotated along its major axis. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `SegmentedStyleCount` | `Long` | read-only | Returns the number of segmented styles defined for the referenced graphic object. |
| `ModelWelds` | [ModelWelds](ModelWelds.md) | read-only | Returns the ModelWelds collection object. |
| `BendAngle` | `Double` | read-only | Returns the bend angle from the underlying sheet metal model. |
| `BendRadius` | `Double` | read-only | Returns the bend radius from the underlying sheet metal model. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetReferenceKey([out] FullName As String*, [out] ReferenceKey As SAFEARRAY(Byte)*, [out] KeySize As Long*)` | `void` | Returns a reference key for the edge in the model. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `GetStartPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the start point for the referenced object. |
| `GetEndPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the end point of the referenced object. |
| `GetCenterPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the point that is the center of the referenced object. |
| `GetMajorAxis([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the major axis vector for the referenced object. |
| `GetMinorAxis([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the minor axis vector on the object. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `GetSegmentedStyle(Index As Long, [out] x1 As Double*, [out] y1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] style As Object*)` | `void` | Returns the start point, end point, and linear style applied to a specified segment of a 2-D geometry object. |
