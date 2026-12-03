<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyThreads

## AssemblyThreads

*dispinterface* · `{94696B94-15E1-4EBB-9D47-ADB11109992A}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Count` | `Long` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AssemblyThread*](AssemblyThread.md) |  |
| `Add(Holedata As Object, NumberOfCylinders As Long, CylinderArray As SAFEARRAY(Object)*, CylinderEndArray As SAFEARRAY(Object)*, CylinderEndTypes As SAFEARRAY(FeaturePropertyConstants)*, [Reserved2 As Variant])` | [AssemblyThread*](AssemblyThread.md) |  |
