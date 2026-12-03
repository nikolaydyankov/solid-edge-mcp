<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFeaturesHoles

## AssemblyFeaturesHoles

*dispinterface* · `{F9BD12A7-6AC8-4BB8-AB14-9A6F00E0B6F6}`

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
| `Item(Index As Variant)` | [AssemblyFeaturesHole*](AssemblyFeaturesHole.md) |  |
| `Add(nNumScopeParts As ULong, pScopeParts As SAFEARRAY(IUnknown)*, nNumProfiles As ULong, pProfiles As SAFEARRAY(IUnknown)*, pExtentSide As FeaturePropertyConstants*, pHoledata As IUnknown, ExtentType As FeaturePropertyConstants, pHoleDepth As Double*, pFromSurfOrPlane As IUnknown, pToSurfOrPlane As IUnknown, pKeyPoint As IUnknown, pKeyPointFlags As KeyPointExtentConstants*)` | [AssemblyFeaturesHole*](AssemblyFeaturesHole.md) |  |
