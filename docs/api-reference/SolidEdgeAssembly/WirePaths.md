<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / WirePaths

## WirePaths

*dispinterface* · `{6BEEF21F-EEE4-4445-B4FB-AE569D78E7F5}`

A collection of WirePath objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [WirePath*](WirePath.md) | The items in a collection. |
| `Add(Name As String)` | [WirePath*](WirePath.md) | Adds an occurrence of the referenced object. |
| `Delete(WirePath As WirePath*)` | `void` | Deletes the referenced object. |
