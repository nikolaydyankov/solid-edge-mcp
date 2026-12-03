<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartConfiguration

## PartConfiguration

*dispinterface* · `{6C516084-B566-4C09-8037-A51BE51D31AB}`

An occurrence of a PartConfiguration.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Apply()` | `void` | Applies the configuration. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Update()` | `void` | Updates the configuration. |
