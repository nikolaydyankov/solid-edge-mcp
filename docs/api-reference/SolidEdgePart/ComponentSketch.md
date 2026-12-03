<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ComponentSketch

## ComponentSketch

*dispinterface* · `{B42820D3-3537-4CA3-AF14-AA6148D57DD9}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Profiles` | [Profiles*](Profiles.md) | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Name` | `String` | read/write |  |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only |  |
| `Style` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | read/write |  |
| `ShowSketchColors` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
