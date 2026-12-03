<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFeaturesExtrudedProtrusions

## AssemblyFeaturesExtrudedProtrusions

*dispinterface* · `{46140580-2EB5-4A7D-A84B-259E5895F1B9}`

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
| `Item(Index As Variant)` | [AssemblyFeaturesExtrudedProtrusion*](AssemblyFeaturesExtrudedProtrusion.md) |  |
| `Add(nNumProfiles As Long, pProfiles As SAFEARRAY(IUnknown)*, ExtentType As FeaturePropertyConstants, pExtentSide As FeaturePropertyConstants*, profileSide As FeaturePropertyConstants, pdDistance As Double*, pKeyPoint As IUnknown, pKeyPointFlags As KeyPointExtentConstants*, pFromSurfOrPlane As IUnknown, pToSurfOrPlane As IUnknown)` | [AssemblyFeaturesExtrudedProtrusion*](AssemblyFeaturesExtrudedProtrusion.md) |  |
