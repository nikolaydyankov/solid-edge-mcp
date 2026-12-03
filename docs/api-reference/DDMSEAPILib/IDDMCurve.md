<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMCurve

## IDDMCurve

*dispinterface* · `{AE1C6E6C-43D6-11D5-BFB4-009027DFCC3E}`

IDDMCurve Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `PointNumber` | `Long` | read-only | property PointNumber |
| `FitType` | `Long` | read/write | property FitType |
| `FitPointNumber` | `Long` | read/write | property FitPointNumber |
| `FitTolerance` | `Double` | read/write | property FitTolerance |
| `MaterialSideFlipped` | `Long` | read/write | property MaterialSideFlipped |
| `SourceObjects` | `Object` | read-only | property SourceObjects |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `ClearSourceObjects()` | `void` | method ClearSourceObjects |
| `AddSourceObject(source As Object)` | `void` | method AddSourceObject |
| `GetPoints(points As SAFEARRAY(Double)*)` | `void` | method GetPoints |
| `SetPoints(points As SAFEARRAY(Double)*)` | `void` | method SetPoints |
