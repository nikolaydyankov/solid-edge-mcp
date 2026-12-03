<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Splices

## Splices

*dispinterface* · `{DEE1D93D-7B22-4689-ADB5-2F4CB0AE6F2E}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Type` | [HarnessTypeConstants](enums.md#harnesstypeconstants) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Splice*](Splice.md) |  |
| `Add(dSpliceX As Double, dSpliceY As Double, dSpliceZ As Double, NumberOfConductors As Long, ConductorArray As SAFEARRAY(Object)*, ConductorDescription As String)` | [Splice*](Splice.md) |  |
