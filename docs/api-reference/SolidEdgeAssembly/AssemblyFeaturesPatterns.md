<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFeaturesPatterns

## AssemblyFeaturesPatterns

*dispinterface* · `{F9BD12A7-6AC8-4BB8-AB14-9A6F00E0B6F2}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AssemblyFeaturesPattern*](AssemblyFeaturesPattern.md) |  |
| `Add(NumberOfFeatures As Long, ppFeaturesArray As SAFEARRAY(IUnknown)*, Profile As IUnknown, PatternType As FeaturePropertyConstants)` | [AssemblyFeaturesPattern*](AssemblyFeaturesPattern.md) |  |
