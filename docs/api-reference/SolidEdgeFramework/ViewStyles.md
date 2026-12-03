<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ViewStyles

## ViewStyles

*dispinterface* · `{CEED3415-D723-11CE-8173-08003601E504}`

A collection of ViewStyle objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [ViewStyle*](ViewStyle.md) | The items in a collection. |
| `Add(Name As String, Parent As String)` | [ViewStyle*](ViewStyle.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
| `GetStyleByID(StyleID As Long)` | `Object` | Returns a style object from a collection, given the style's ID number. |
| `AddFromFile(Filename As String, StyleName As String)` | [ViewStyle*](ViewStyle.md) |  |
