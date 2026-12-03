<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / WireRuns

## WireRuns

*dispinterface* · `{EF92F8C0-4439-485A-870F-4AB555BA5938}`

A collection of WireRun objects.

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
| `Item(Index As Variant)` | [WireRun*](WireRun.md) | The items in a collection. |
| `Add(PartFileName As String, [PartTemplateFileName As Variant], [PartFileDirectory As Variant])` | [WireRun*](WireRun.md) | Adds an occurrence of the referenced object. |
| `Delete(WireRun As WireRun*)` | `void` | Deletes the referenced object. |
