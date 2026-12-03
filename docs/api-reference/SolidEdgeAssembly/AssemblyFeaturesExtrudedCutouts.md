<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFeaturesExtrudedCutouts

## AssemblyFeaturesExtrudedCutouts

*dispinterface* · `{F9BD12A7-6AC8-4BB8-AB14-9A6F00E0B6F7}`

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
| `Item(Index As Variant)` | [AssemblyFeaturesExtrudedCutout*](AssemblyFeaturesExtrudedCutout.md) |  |
| `Add(nNumScopeParts As Long, pScopeParts As SAFEARRAY(IUnknown)*, nNumProfiles As Long, pProfiles As SAFEARRAY(IUnknown)*, ExtentType As FeaturePropertyConstants, pExtentSide As FeaturePropertyConstants*, profileSide As FeaturePropertyConstants, pdDistance As Double*, pKeyPoint As IUnknown, pKeyPointFlags As KeyPointExtentConstants*, pFromSurfOrPlane As IUnknown, pToSurfOrPlane As IUnknown)` | [AssemblyFeaturesExtrudedCutout*](AssemblyFeaturesExtrudedCutout.md) |  |
