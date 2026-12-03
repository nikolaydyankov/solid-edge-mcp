<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / AttributeSets

## AttributeSets

*dispinterface* · `{89694166-9634-11D3-A3FE-0004AC969602}`

Represents a collection of AttributeSet objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AttributeSet*](AttributeSet.md) | The items in a collection. |
| `Add(Name As String)` | [AttributeSet*](AttributeSet.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
