<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFeaturesMirrors

## AssemblyFeaturesMirrors

*dispinterface* · `{F9BD12A7-6AC8-4BB8-AB14-9A6F00E0B6F1}`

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
| `Item(Index As Variant)` | [AssemblyFeaturesMirror*](AssemblyFeaturesMirror.md) |  |
| `Add(NumberOfFeatures As Long, ppFeaturesArray As SAFEARRAY(IUnknown)*, pMirrorPlane As IUnknown, MirrorType As FeaturePropertyConstants)` | [AssemblyFeaturesMirror*](AssemblyFeaturesMirror.md) |  |
