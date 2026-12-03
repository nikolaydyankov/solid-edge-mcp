<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFeaturesRevolvedProtrusions

## AssemblyFeaturesRevolvedProtrusions

*dispinterface* · `{CD32E37A-471C-475C-BD78-E628DAC1A79A}`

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
| `Item(Index As Variant)` | [AssemblyFeaturesRevolvedProtrusion*](AssemblyFeaturesRevolvedProtrusion.md) |  |
| `Add(nNumProfiles As Long, pProfiles As SAFEARRAY(IUnknown)*, pRefAxis As IUnknown, ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, profileSide As FeaturePropertyConstants, pdAngle As Double*, KeyPointOrTangentFace As IUnknown, KeyPointFlags As KeyPointExtentConstants*, pFromSurface As IUnknown, pToSurface As IUnknown)` | [AssemblyFeaturesRevolvedProtrusion*](AssemblyFeaturesRevolvedProtrusion.md) |  |
