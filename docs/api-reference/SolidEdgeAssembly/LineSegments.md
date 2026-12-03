<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / LineSegments

## LineSegments

*dispinterface* · `{56A41243-9B92-11D3-8FD4-00C04FA15548}`

Represents a collection of LineSegment objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [LineSegment*](LineSegment.md) | The items in a collection. |
| `Add(StartPoint As SAFEARRAY(Double)*, EndPoint As SAFEARRAY(Double)*)` | [LineSegment*](LineSegment.md) | Adds an occurrence of the referenced object. |
