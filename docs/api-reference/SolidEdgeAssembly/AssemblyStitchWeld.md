<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyStitchWeld

## AssemblyStitchWeld

*dispinterface* · `{4C65F6CA-774C-4FEF-84A0-37D1FC24FC02}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Name` | `String` | read/write |  |
| `Visible` | `Boolean` | read/write |  |
| `Suppress` | `Boolean` | read/write |  |
| `AnnotationFormat` | [StitchWeldAnnotationFormat](../SolidEdgePart/enums.md#stitchweldannotationformat) | read/write |  |
| `Type` | [StitchWeldType](../SolidEdgePart/enums.md#stitchweldtype) | read/write |  |
| `StartOffset` | `Double` | read/write |  |
| `EndOffset` | `Double` | read/write |  |
| `BeadLength` | `Double` | read/write |  |
| `GapLength` | `Double` | read/write |  |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](../SolidEdgePart/enums.md#featurestatusconstants) | read-only |  |
| `FeatureType` | [FeatureTypeConstants](../SolidEdgePart/enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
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
