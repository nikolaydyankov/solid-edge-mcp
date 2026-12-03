<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / FillStyles

## FillStyles

*dispinterface* · `{6457BB91-1AE1-11CF-8ED0-080036062402}`

A collection of FillStyle objects.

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
| `Item(Index As Variant)` | [FillStyle*](FillStyle.md) | The items in a collection. |
| `Add(Name As String, Parent As String)` | [FillStyle*](FillStyle.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
