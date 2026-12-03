<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / ItemNumbers

## ItemNumbers

*dispinterface* · `{E87200E9-06FE-4C84-96CA-BB3E7A109826}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `NextAvailableItemNumber` | `Int` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetItemNumberPreferences([out] Mode As ItemNumberModeConstants*, [out] ExpandWeldmentSubassemblies As Boolean*, [out] StartNumber As Int*, [out] IncrementBy As Int*)` | `void` |  |
| `SetItemNumberPreferences(Mode As ItemNumberModeConstants, ExpandWeldmentSubassemblies As Boolean, StartNumber As Int, IncrementBy As Int)` | `void` |  |
| `IsInUse(ItemNumber As Int, [out] ItemNumberInUse As Boolean*)` | `void` |  |
| `Regenerate()` | `void` |  |
| `RemoveUnusedItemNumbers()` | `void` |  |
