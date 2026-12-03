<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / CurveSegments

## CurveSegments

*dispinterface* · `{3823602A-1748-4108-A76B-6E3F8C6FFD48}`

Collection of CurveSegment objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only | The items in a collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [CurveSegment*](CurveSegment.md) | The items in a collection. |
| `Add(PathSegmentsCount As Long, PathSegments As SAFEARRAY(Object)*, [out] Validation As CurveSegmentValidationConstants*)` | [CurveSegment*](CurveSegment.md) | Adds an occurrence of the referenced object. |
