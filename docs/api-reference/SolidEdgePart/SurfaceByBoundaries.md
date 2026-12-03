<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SurfaceByBoundaries

## SurfaceByBoundaries

*dispinterface* · `{36F19968-88E4-4D92-80DC-48649C5D6E6A}`

Returns the SurfaceByBoundaries collection object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [SurfaceByBoundary*](SurfaceByBoundary.md) | The items in a collection. |
| `Add(NumberOfEdges As Long, [in,out] EdgesArray As SAFEARRAY(Object)*, [NumberOfExcludeEdges As Variant], [ExcludeEdgesArray As Variant], [Tangent As Variant])` | [SurfaceByBoundary*](SurfaceByBoundary.md) | Adds an occurrence of the referenced object. |
| `AddEx(NumberOfEdges As Long, [in,out] EdgesArray As SAFEARRAY(Object)*, [NumberOfExcludeEdges As Variant], [ExcludeEdgesArray As Variant], [Tangent As Variant], [NumberOfGuideWires As Variant], [GuideWireArray As Variant], [FaceMerge As SurfaceByBoundaryPatchTopology], [FillPreference As SurfaceByBoundaryFillPreference], [InternalEdgeOption As SurfaceByBoundaryInternalSmoothness])` | [SurfaceByBoundary*](SurfaceByBoundary.md) | Adds an occurrence of the referenced object. |
| `Add3(NumberOfEdges As Long, EdgeArray As SAFEARRAY(Object)*, NumberOfEdgesForTangentTypes As Long, EdgesForTangentTypes As SAFEARRAY(Object)*, TangentTypeArray As SAFEARRAY(SurfaceByBoundaryTangencyType)*, NumberOfTangentFaces As Long, TangentFaceArray As SAFEARRAY(Object)*, NumberOfGuideWires As Long, GuideWireArray As SAFEARRAY(Object)*, CloseBoundaryOption As Boolean, FaceMerge As SurfaceByBoundaryPatchTopology)` | [SurfaceByBoundary*](SurfaceByBoundary.md) | Adds an occurrence of the referenced object. |
