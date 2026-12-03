<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / ComponentLayout

## ComponentLayout

*dispinterface* · `{79851EAD-D9B4-404D-ABAA-2BD78ECC3436}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Profile` | `Object` | read-only |  |
| `Name` | `String` | read/write |  |
| `RefPlane` | [AsmRefPlane*](AsmRefPlane.md) | read-only |  |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
