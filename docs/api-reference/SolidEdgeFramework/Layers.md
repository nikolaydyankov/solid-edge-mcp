<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Layers

## Layers

*dispinterface* · `{FD092650-DBEF-11CE-9DF3-08003601E012}`

A collection of Layer objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `ActiveLayer` | [Layer*](Layer.md) | read-only | Returns the active Layer object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Layer*](Layer.md) | The items in a collection. |
| `Add(Name As String)` | [Layer*](Layer.md) | Adds an occurrence of the referenced object. |
