<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DVPoint2d

## DVPoint2d

*dispinterface* · `{295FC019-9748-4764-8D0A-F7BF9210F43D}`

A part or assembly derived point in the DrawingView.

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
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `x` | `Double` | read-only | Sets and returns the x coordinate of the referenced Point2d object. |
| `y` | `Double` | read-only | Sets and returns the y coordinate of the referenced Point2d object. |
| `SegmentedStyleCount` | `Long` | read-only | Returns the number of segmented styles defined for the referenced graphic object. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetReferenceKey([out] FullName As String*, [out] ReferenceKey As SAFEARRAY(Byte)*, [out] KeySize As Long*)` | `void` | Returns a reference key for the edge in the model. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `GetPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the referenced Point2d object. |
| `GetSegmentedStyle(Index As Long, [out] x1 As Double*, [out] y1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] style As Object*)` | `void` | Returns the start point, end point, and linear style applied to a specified segment of a 2-D geometry object. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
