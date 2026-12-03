<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AttachedProperty

## AttachedProperty

*dispinterface* · `{F33ED6E0-F67B-11D2-BDB9-08003641AB02}`

Represents an occurrence of a custom property with values assigned for a specific topological element.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `Type` | [PropertyTypeConstants](enums.md#propertytypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Value` | `Variant` | read/write | Returns the name of the application, the value of a dimension, the value of a custom property, or the value of a variable. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
