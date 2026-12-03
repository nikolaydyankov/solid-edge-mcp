<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Pipe

## Pipe

*dispinterface* · `{E9FA6F43-8E39-44BB-B092-803DE2BCCDE2}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Name` | `String` | read/write |  |
| `Visible` | `Boolean` | read/write |  |
| `PipeSegmentStandard` | `String` | read/write |  |
| `PipeFittingStandard` | `String` | read/write |  |
| `DefaultEndTreatment` | [PipeFittingEndTreatmentConstants](enums.md#pipefittingendtreatmentconstants) | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetPipeSegments([out] NumPipeSegments As Long*, [in,out] PipeSegmentOccurrences As SAFEARRAY(Object)*)` | `void` |  |
| `GetPipeFittings([out] NumPipeFittings As Long*, [in,out] PipeFittingOccurrences As SAFEARRAY(Object)*, [in,out] FittingTypes As SAFEARRAY(PipeFittingTypeConstants)*)` | `void` |  |
| `GetPipeLengths([out] NumPipeSegments As Long*, [in,out] PipeSegmentOccurrences As SAFEARRAY(Object)*, [in,out] LineSegments As SAFEARRAY(Object)*, [in,out] PipeSegmentLength As SAFEARRAY(Double)*)` | `void` |  |
| `Delete()` | `void` |  |
| `RotateFittings(PipeFittingOccurrences As SAFEARRAY(Object), dValue As Double)` | `void` |  |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
