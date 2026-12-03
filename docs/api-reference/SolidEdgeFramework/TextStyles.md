<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / TextStyles

## TextStyles

*dispinterface* · `{C47B7D12-EC6B-11CE-A7C0-080036D40102}`

A collection of TextStyle objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Application` | `Object` | read-only | Returns the active application object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Active` | `String` | read/write | Sets and returns the name of the active style object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [TextStyle*](TextStyle.md) | The items in a collection. |
| `Add(Name As String, Parent As String)` | [TextStyle*](TextStyle.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
