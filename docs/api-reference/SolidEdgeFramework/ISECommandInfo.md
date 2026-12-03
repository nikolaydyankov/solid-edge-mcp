<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISECommandInfo

## ISECommandInfo

*interface* · `{89400A0E-036A-45C9-A3D9-C3834DBA59D2}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Caption` | `String` | read-only | Returns the name of the referenced object. |
| `Id` | `Long` | read-only | Returns the ID for the referenced built-in command bar control. |
| `Tooltip` | `String` | read-only |  |
| `Description` | `String` | read-only |  |
| `BuiltIn` | `Boolean` | read-only | Specifies whether the control is a built-in command or a standard Solid Edge commnd. |
| `Icon` | `Long` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SaveImage(Filename As String, [Background As Variant])` | `void` |  |
