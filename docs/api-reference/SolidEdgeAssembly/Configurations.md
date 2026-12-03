<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Configurations

## Configurations

*dispinterface* · `{62BA35E0-0E79-11D5-B9BD-0004AC969177}`

Represents a collection of Configuration objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Dirty` | `Boolean` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Configuration*](Configuration.md) | The items in a collection. |
| `Apply(Index As Variant, [ActivationOverride As Variant], [SimplifyOverride As Variant])` | `void` | Applies the specified configuration. |
| `Add(Name As String)` | [Configuration*](Configuration.md) |  |
| `AddDerivedConfig(nConfig As Int, nZones As Int, nQueries As Int, ppsaConfigList As Variant*, ppsaZoneList As Variant*, ppsaQueryList As Variant*, bstrNewConfigName As String)` | [Configuration*](Configuration.md) |  |
| `Save()` | `void` |  |
| `GetConfigComponentList(bstrConfigName As String, [in,out] bstrActiveComponentList As SAFEARRAY(String)*)` | `void` |  |
