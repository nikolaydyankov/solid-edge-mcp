<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AFGrooveWeld

## AFGrooveWeld

*dispinterface* · `{BC71E8B8-1AEE-484A-B642-20FDA2CC7DD7}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Name` | `String` | read/write |  |
| `Visible` | `Boolean` | read/write |  |
| `Suppress` | `Boolean` | read/write |  |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](../SolidEdgePart/enums.md#featurestatusconstants) | read-only |  |
| `FeatureType` | [FeatureTypeConstants](../SolidEdgePart/enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `AssemblyBody` | [AssemblyBody*](AssemblyBody.md) | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Recompute()` | `void` |  |
| `Delete()` | `void` |  |
| `GoTo()` | `void` |  |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
| `GetLabelWeldData([out] Object As Object*)` | `void` |  |
