<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PropertyDefinition

## PropertyDefinition

*dispinterface* · `{31B68EB0-F639-11D2-BDB9-08003641AB02}`

Represents an occurrence of a custom property available for a Part or Sheet Metal document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Type` | [PropertyTypeConstants](enums.md#propertytypeconstants) | read/write | Specifies the type of the object being referenced. |
| `Value` | `Variant` | read/write | Sets or returns the value of the custom property. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
