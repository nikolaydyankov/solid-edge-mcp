<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Layout

## Layout

*dispinterface* · `{3C883F03-9BDF-11D3-A473-00500471D7AC}`

An Assembly Layout object

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Profile` | `Object` | read-only | Returns the Profile object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `RefPlane` | [AsmRefPlane*](AsmRefPlane.md) | read-only | Returns the AsmRefPlane object for the referenced Layout object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `ShowSketchColors` | `Boolean` | read/write |  |
| `Style` | `String` | read/write |  |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](../SolidEdgePart/enums.md#featurestatusconstants) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
