<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / DeleteBlends

## DeleteBlends

*dispinterface* · `{2D403366-58CF-11D4-A5CE-00C04FA154F6}`

Represents a collection of Delete Blend features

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
| `Item(index As Variant)` | [DeleteBlend*](DeleteBlend.md) | The items in a collection. |
| `Add(BlendsToDelete As Object)` | [DeleteBlend*](DeleteBlend.md) | Adds an occurrence of the referenced object. |
