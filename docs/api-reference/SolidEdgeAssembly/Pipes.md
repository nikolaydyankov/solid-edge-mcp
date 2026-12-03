<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Pipes

## Pipes

*dispinterface* · `{BBE010EF-74C6-41DC-AAA0-4B5CAB16E317}`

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
| `Item(Index As Variant)` | [Pipe*](Pipe.md) |  |
| `Add(dPipeDiameter As Double, NumPaths As Long, Path As SAFEARRAY(Object)*, bAllowGradient As Boolean, dGradientValue As Double, PipeFileName As String, ElbowFileName As String, TeeFileName As String, CrossFileName As String, CouplingFileName As String)` | [Pipe*](Pipe.md) |  |
