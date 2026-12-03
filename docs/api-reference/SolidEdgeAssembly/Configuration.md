<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Configuration

## Configuration

*dispinterface* · `{7BF47882-0E78-11D5-B9BD-0004AC969177}`

A set of assembly configuration settings.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read-only |  |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only |  |
| `ConfigurationType` | [ConfigurationTypeConstants](enums.md#configurationtypeconstants) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Apply([ActivationOverride As Variant], [SimplifyOverride As Variant])` | `void` | Applies the configuration. |
| `Delete()` | `void` |  |
| `Update()` | `void` |  |
| `Save()` | `void` |  |
