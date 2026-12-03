<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / TablePage

## TablePage

*dispinterface* · `{BCCFF534-1C09-4AE4-8FD8-BCB3ED787B31}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Sheet` | `String` | read/write | Gets or sets the Sheet on which the TablePage resides. |
| `Height` | `Double` | read-only | Gets the height of the TablePage in database units (meters). |
| `Width` | `Double` | read-only | Gets the width of the table page in database units (meters). |
| `RotationAngle` | `Double` | read/write | Gets or sets the rotation angle of the page in radians. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Gets the origin position of the TablePage on the sheet in database units (meters). |
| `SetOrigin(x As Double, y As Double)` | `void` | Sets the origin position of the TablePage on the sheet in database units (meters). |
