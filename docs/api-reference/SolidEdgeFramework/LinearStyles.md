<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / LinearStyles

## LinearStyles

*dispinterface* · `{E4D115C0-4999-11CE-A82A-08003601E855}`

A collection of LinearStyle objects.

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
| `Item(Index As Variant)` | [LinearStyle*](LinearStyle.md) | The items in a collection. |
| `Add(Name As String, Parent As String)` | [LinearStyle*](LinearStyle.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
