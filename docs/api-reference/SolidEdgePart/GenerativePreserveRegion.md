<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativePreserveRegion

## GenerativePreserveRegion

*dispinterface* · `{A8F09340-4BA6-4FBE-A28B-A46C1C0A6472}`

Generative Design preserve region object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `IsValid` | `Boolean` | read-only | Returns true if preserve region is valid. |
| `MaterialOffset` | `Double` | read/write | The material offset of the preserve region. |
| `Color` | `Long` | read/write | The color of the preserve region. |
| `GeometryCount` | `Long` | read-only | Returns the number of preserve region geometries. |
| `Suppress` | `Boolean` | read/write | Whether or not the preserve region is suppressed from participating in the study. |
| `Visible` | `Boolean` | read/write | Whether or not the preserve region is displayed. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `GetGeometries([out] Geometries As SAFEARRAY(Object)*)` | `void` | Returns the geometries affected by the preserve region. |
| `SetGeometries(Geometries As SAFEARRAY(Object)*)` | `void` | Sets the geometries that are affected by the preserve region. |
| `Duplicate()` | [GenerativePreserveRegion*](GenerativePreserveRegion.md) | Creates a duplicate copy of the Generative Design preserve region. |
