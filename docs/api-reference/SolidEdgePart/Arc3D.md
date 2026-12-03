<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Arc3D

## Arc3D

*dispinterface* · `{793EB3D4-768E-4FC4-A4C8-101F3752C19C}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Style` | `Object` | read-only |  |
| `Radius` | `Double` | read/write | Returns Sketch 3D Arc 3D Radius |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
| `GetKeypointPosition(KeypointType As Sketch3DKeypointType, [in,out] KeyPointPosition As SAFEARRAY(Double)*)` | `void` |  |
| `GetNormal([in,out] Normal As SAFEARRAY(Double)*)` | `void` | Returns the normal for the Arc 3D sketch object |
