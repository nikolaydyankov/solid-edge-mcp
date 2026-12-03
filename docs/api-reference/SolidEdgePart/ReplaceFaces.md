<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ReplaceFaces

## ReplaceFaces

*dispinterface* · `{E0736421-B12C-11D2-9778-080036EDE102}`

Represents a collection of ReplaceFace objects.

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
| `Item(index As Variant)` | [ReplaceFace*](ReplaceFace.md) | The items in a collection. |
| `Add(FacesToReplace As Object, ReplaceSurface As Object)` | [ReplaceFace*](ReplaceFace.md) | Adds an occurrence of the referenced object. |
