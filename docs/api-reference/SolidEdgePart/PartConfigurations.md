<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartConfigurations

## PartConfigurations

*dispinterface* · `{E94DFCA5-5F5C-44C1-8E59-54EC09457448}`

A collection of PartConfiguration objects.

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
| `Item(index As Variant)` | [PartConfiguration*](PartConfiguration.md) | The items in a collection. |
| `Add(ConfigurationName As String)` | [PartConfiguration*](PartConfiguration.md) | Adds an occurrence of the referenced object. |
| `Find(ConfigurationName As String)` | [PartConfiguration*](PartConfiguration.md) | Find a configuration by name. |
| `ApplyMultiple(NumOfConfigurations As Long, [in,out] ConfigurationArray As SAFEARRAY(Object)*)` | `void` | Applies multiple configurations. |
| `TakeSnapshot()` | `void` | Take a snapshot of the current configuration. |
| `RestoreSnapshot()` | `void` | Restore the configuration from the snapshot. |
