<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / TextCharStyles

## TextCharStyles

*dispinterface* · `{5684E0E1-24DE-11CF-A80A-080036D40102}`

A collection of TextCharStyle objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Application` | `Object` | read-only | Returns the active application object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [TextCharStyle*](TextCharStyle.md) | The items in a collection. |
| `Add(Name As String, Parent As String)` | [TextCharStyle*](TextCharStyle.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
