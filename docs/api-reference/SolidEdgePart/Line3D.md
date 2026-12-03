<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Line3D

## Line3D

*dispinterface* · `{50FB6C54-8F28-47F7-A3EA-FE7223CC130F}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Length` | `Double` | read/write | Returns Sketch 3D Line Length. |
| `Style` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
| `GetKeypointPosition(KeypointType As Sketch3DKeypointType, [in,out] KeyPointPosition As SAFEARRAY(Double)*)` | `void` |  |
