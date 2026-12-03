<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyDrivenPartFeaturesHoles

## AssemblyDrivenPartFeaturesHoles

*dispinterface* · `{ACAB90CD-5BD7-4B44-AE91-8C465BA65223}`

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
| `Item(Index As Variant)` | [AssemblyDrivenPartFeaturesHole*](AssemblyDrivenPartFeaturesHole.md) |  |
| `Add(nNumScopeParts As ULong, pScopeParts As SAFEARRAY(IUnknown)*, nNumProfiles As ULong, pProfiles As SAFEARRAY(IUnknown)*, pExtentSide As FeaturePropertyConstants*, pHoledata As IUnknown, ExtentType As FeaturePropertyConstants, pHoleDepth As Double*, pFromSurfOrPlane As IUnknown, pToSurfOrPlane As IUnknown, pKeyPoint As IUnknown, pKeyPointFlags As KeyPointExtentConstants*)` | [AssemblyDrivenPartFeaturesHole*](AssemblyDrivenPartFeaturesHole.md) |  |
