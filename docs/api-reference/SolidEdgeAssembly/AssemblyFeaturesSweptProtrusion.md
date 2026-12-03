<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFeaturesSweptProtrusion

## AssemblyFeaturesSweptProtrusion

*dispinterface* · `{E167D214-AA7A-4DCA-AF29-B382CD8A9AF0}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Name` | `String` | read/write |  |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only |  |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only |  |
| `FacesByRay(Xorigin As Double, Yorigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only |  |
| `Suppress` | `Boolean` | read/write |  |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](../SolidEdgePart/enums.md#featurestatusconstants) | read-only |  |
| `FeatureType` | [FeatureTypeConstants](../SolidEdgePart/enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `AssemblyBody` | [AssemblyBody*](AssemblyBody.md) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] X1 As Double*, [out] Y1 As Double*, [out] Z1 As Double*, [out] X2 As Double*, [out] Y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` |  |
| `RollToFeature()` | `void` |  |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
