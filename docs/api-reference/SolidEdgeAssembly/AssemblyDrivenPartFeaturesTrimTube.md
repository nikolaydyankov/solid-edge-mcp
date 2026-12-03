<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyDrivenPartFeaturesTrimTube

## AssemblyDrivenPartFeaturesTrimTube

*dispinterface* · `{3FD4E9F0-4F0F-4EAB-85D8-FF9D95E48255}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Name` | `String` | read/write |  |
| `Suppress` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetPrimaryTube(pPrimaryTube As Object)` | `void` |  |
| `GetPrimaryTube()` | `Object` |  |
| `SetSecondaryTubes(NumSecondaryTubes As Long, pSecondaryTubes As SAFEARRAY(Object))` | `void` |  |
| `GetSecondaryTubes([out] NumSecondaryTubes As Long*, [out] pSecondaryTubes As SAFEARRAY(Object)*)` | `void` |  |
| `Delete()` | `void` |  |
| `RollToFeature()` | `void` |  |
