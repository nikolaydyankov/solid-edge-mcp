<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / PropertyEx

## PropertyEx

*dispinterface* · `{A5494C57-1529-4333-A992-C7D893E549E8}`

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
| `GetProps([out] bstName As String*, [out] Value As Variant*, [out] Type As Variant*)` | `void` | Gets all properties of a Property - Name, Value and Type. |
