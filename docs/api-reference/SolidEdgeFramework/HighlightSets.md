<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / HighlightSets

## HighlightSets

*dispinterface* · `{C2C04AB3-C764-11D2-BEC4-080036B4D502}`

A collection of HighLightSet objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [HighlightSet*](HighlightSet.md) | The items in a collection. |
| `Add()` | [HighlightSet*](HighlightSet.md) | Adds an occurrence of the referenced object. |
