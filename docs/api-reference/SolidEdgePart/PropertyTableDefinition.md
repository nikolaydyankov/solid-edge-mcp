<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PropertyTableDefinition

## PropertyTableDefinition

*dispinterface* · `{00AD18F0-F622-11D2-BDB9-08003641AB02}`

Represents an occurrence of a set of custom properties available for a Part or Sheet Metal document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `PropertyDefinitions` | [PropertyDefinitions*](PropertyDefinitions.md) | read-only | Returns a member of the PropertyDefinitions object for the referenced PropertyTableDefinition object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `SaveToTemplate([Overwrite As Variant])` | `void` | Saves the referenced PropertyTableDefinition to the active template. |
