<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeGlobalGravityLoad

## GenerativeGlobalGravityLoad

*dispinterface* · `{F7021E3A-4C8A-49AC-8293-DDE7EB40A89D}`

Generative Design global gravity load object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Suppress` | `Boolean` | read/write | Whether or not the gravity load is suppressed from participating in the study. |
| `Color` | `Long` | read/write | The color used to display the gravity load. |
| `Visible` | `Boolean` | read/write | Whether or not the gravity load is displayed. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `SetGravityComponents(x As Double, y As Double, z As Double)` | `void` | Whether or not the gravity load is displayed. |
| `GetGravityComponents([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Whether or not the gravity load is displayed. |
