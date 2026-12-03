<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Property

## Property

*dispinterface* · `{AED8FE63-3129-11D1-BC83-0800360E1E02}`

A user-defined document attribute.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `Value` | `Variant` | read/write | Returns the name of the application, the value of a dimension, the value of a custom property, or the value of a variable. |
| `Type` | `Variant` | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Id()` | `Variant` | Specifies the ID of the property. |
