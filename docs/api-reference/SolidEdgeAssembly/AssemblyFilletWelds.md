<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFilletWelds

## AssemblyFilletWelds

*dispinterface* · `{077D07C4-D3A5-4A21-B442-2DD3ECC56189}`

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
| `Item(Index As Variant)` | [AssemblyFilletWeld*](AssemblyFilletWeld.md) |  |
| `Add(NumberOfBaseFaces As Long, BaseFaces As SAFEARRAY(Object)*, NumberOfTargetFaces As Long, TargetFaces As SAFEARRAY(Object)*, pLabelWeldDataObject As Object, eSetbackType As FilletWeldSetbackConstants, dBaseThickness As Double, dTargetThickness As Double)` | [AssemblyFilletWeld*](AssemblyFilletWeld.md) |  |
