<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / ArcSegments

## ArcSegments

*dispinterface* · `{CB5D5636-3BE3-11D4-B991-0004AC969177}`

Represents a collection of ArcSegment objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [ArcSegment*](ArcSegment.md) | The items in a collection. |
| `Add(StartPoint As SAFEARRAY(Double)*, EndPoint As SAFEARRAY(Double)*, PlanePoint As SAFEARRAY(Double)*)` | [ArcSegment*](ArcSegment.md) | Adds an occurrence of the referenced object. |
