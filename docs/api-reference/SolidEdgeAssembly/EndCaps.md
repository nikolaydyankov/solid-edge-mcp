<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / EndCaps

## EndCaps

*dispinterface* · `{E0222CE6-8BDC-4F59-8B8F-0C61B0327E11}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [EndCap*](EndCap.md) | The items in a collection. |
| `Add(NumSegments As Long, SegmentIds As SAFEARRAY(Long), [MaterialName As String], [CreateECBasedOnCrossSection As Boolean], [Inset As Boolean], [InsetValue As Double], [Offset As Boolean], [OffsetValue As Double], [RevOffset As Boolean], [CornerTreatment As Boolean], [ChamferFilletValue As Double], [Thickness As Double], [Inward As Boolean], [EndCapTreatment As EndCapTreatmentConstants])` | [EndCap*](EndCap.md) | Adds an occurrence of the referenced object. |
| `Delete(EndCap As EndCap*)` | `void` | Deletes the referenced object. |
