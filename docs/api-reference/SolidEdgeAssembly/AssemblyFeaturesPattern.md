<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFeaturesPattern

## AssemblyFeaturesPattern

*dispinterface* · `{F9BD12A7-6AC8-4BB8-AB14-9A6F00E0B4D7}`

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
| `EdgesForScopePart(ScopePart As IUnknown, EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only |  |
| `FacesForScopePart(ScopePart As IUnknown, FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only |  |
| `FacesByRayForScopePart(ScopePart As IUnknown, Xorigin As Double, Yorigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only |  |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](../SolidEdgePart/enums.md#featurestatusconstants) | read-only |  |
| `FeatureType` | [FeatureTypeConstants](../SolidEdgePart/enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetProfile(pProfile As IUnknown)` | `void` |  |
| `GetProfile()` | `IUnknown` |  |
| `GetParentFeatures([out] NumParentFeatures As Long*, [out] ppParentFeatures As SAFEARRAY(IUnknown)*)` | `void` |  |
| `SetParentFeatures(NumParentFeatures As Long, pParentFeatures As SAFEARRAY(IUnknown))` | `void` |  |
| `GetPatternType()` | [FeaturePropertyConstants](../SolidEdgePart/enums.md#featurepropertyconstants) |  |
| `SetPatternType(PatternType As FeaturePropertyConstants)` | `void` |  |
| `Range([out] X1 As Double*, [out] Y1 As Double*, [out] Z1 As Double*, [out] X2 As Double*, [out] Y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` |  |
| `RollToFeature()` | `void` |  |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
