<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DashStyles

## DashStyles

*dispinterface* · `{DB38638D-C898-42BC-8B0D-338E01B26FB3}`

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
| `Item(Index As Variant)` | [DashStyle*](DashStyle.md) | The items in a collection. |
| `Add(Name As String)` | [DashStyle*](DashStyle.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
