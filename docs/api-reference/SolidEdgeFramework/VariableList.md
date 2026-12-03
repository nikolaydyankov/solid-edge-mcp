<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / VariableList

## VariableList

*dispinterface* · `{1033E6A2-2F02-11CF-BD0C-0800368A1102}`

A list of Variable objects returned from a query.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Int` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `Remove(Index As Variant)` | `void` | Removes a specified object from the referenced collection. |
| `Add(variable As Variant)` | `void` | Adds an occurrence of the referenced object. |
