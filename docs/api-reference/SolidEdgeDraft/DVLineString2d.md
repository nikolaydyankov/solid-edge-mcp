<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DVLineString2d

## DVLineString2d

*dispinterface* · `{09B1C81A-3025-11D4-AB5C-00C04F72E275}`

A part or assembly derived linestring in the DrawingView.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `DrawingView` | [DrawingView*](DrawingView.md) | read-only | Returns the DrawingView for this object. |
| `ModelMember` | [ModelMember*](ModelMember.md) | read-only | Returns the ModelMember for this object. |
| `EdgeType` | [GraphicMemberEdgeTypeConstants](enums.md#graphicmemberedgetypeconstants) | read-only | Returns the EdgeType for this object. |
| `Reference` | [Reference*](../SolidEdgeFramework/Reference.md) | read-only | Returns a Reference object for this object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `Length` | `Double` | read-only | Specifies the length of the referenced object. |
| `VertexCount` | `Long` | read-only | Returns the number of vertices in the referenced object. |
| `Closed` | `Boolean` | read-only | Returns True if the start and end points of the referenced object are coincident. |
| `Area` | `Double` | read-only | Returns the area of the referenced object. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `SegmentedStyleCount` | `Long` | read-only | Returns the number of segmented styles defined for the referenced graphic object. |
| `ModelWelds` | [ModelWelds*](ModelWelds.md) | read-only | Returns the ModelWelds collection object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetReferenceKey([out] FullName As String*, [out] ReferenceKey As SAFEARRAY(Byte)*, [out] KeySize As Long*)` | `void` | Returns a reference key for the edge in the model. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `GetVertices([out] VertexCount As Long*, [in,out] Vertices As SAFEARRAY(Double)*)` | `void` | Returns an array of vertex coordinates in a dimensioning object. |
| `GetVertex(Index As Long, [out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the referenced object based on a specified index. |
| `GetCentroid([out] x As Double*, [out] y As Double*)` | `void` | Returns the coordinates of the centroid of the referenced object. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `GetSegmentedStyle(Index As Long, [out] x1 As Double*, [out] y1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] style As Object*)` | `void` | Returns the start point, end point, and linear style applied to a specified segment of a 2-D geometry object. |
