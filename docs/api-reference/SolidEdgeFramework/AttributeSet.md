<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / AttributeSet

## AttributeSet

*dispinterface* · `{89694167-9634-11D3-A3FE-0004AC969602}`

Represents an occurrence of a user-defined attribute set.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `SetName` | `String` | read-only | Returns the name of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Attribute*](Attribute.md) | The items in a collection. |
| `Add(Name As String, Type As AttributeTypeConstants)` | [Attribute*](Attribute.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
