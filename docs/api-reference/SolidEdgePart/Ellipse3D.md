<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Ellipse3D

## Ellipse3D

*dispinterface* · `{A6D96C83-EF2F-47F6-AAAA-F8CC3D22AB18}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Style` | `Object` | read-only |  |
| `Radius` | `Double` | read/write | Returns Sketch 3D Ellipse 3D Radius |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
| `IsCircle()` | `Boolean` |  |
| `GetKeypointPosition(KeypointType As Sketch3DKeypointType, [in,out] KeyPointPosition As SAFEARRAY(Double)*)` | `void` |  |
| `GetNormal([in,out] Normal As SAFEARRAY(Double)*)` | `void` | Returns the normal for the Ellipse 3D sketch object |
