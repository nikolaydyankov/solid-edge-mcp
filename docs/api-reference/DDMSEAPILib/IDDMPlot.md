<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMPlot

## IDDMPlot

*dispinterface* · `{AE1C6E6E-43D6-11D5-BFB4-009027DFCC3E}`

IDDMPlot Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `AgainstTime` | `Long` | read-only | property AgainstTime |
| `Owner` | `Long` | read/write | method Owner |
| `EntityID(axis As Long)` | `Long` | read-only | method EntityID |
| `Option(axis As Long)` | `Long` | read/write | method Option |
| `Option1(axis As Long)` | `Long` | read/write | method Option1 |
| `Mode(axis As Long)` | `Long` | read/write | method Mode |
| `Title` | `String` | read/write | method Title |
| `XAxisLabel` | `String` | read/write | method XAxisLabel |
| `YAxisLabel(axis As Long)` | `String` | read/write | method YAxisLabel |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddYAxis(elemID As Long, result As DDMPlotResult, component As DDMResultsComponent)` | `void` | method AddYAxis |
| `ExportCSVFile(fileName As String)` | `void` | method ExportCSVFile |
| `SetXAxis(xAxis As DDMPlotXAxis, result As DDMPlotResult, component As DDMResultsComponent, elemID As Long)` | `void` | method SetXAxis |
| `GetXAxis(xAxis As DDMPlotXAxis*, result As DDMPlotResult*, component As DDMResultsComponent*, elemID As Long*)` | `void` | method GetXAxis |
| `Store(pUnk As IUnknown)` | `void` | method Store |
| `Load(pUnk As IUnknown)` | `void` | method Load |
| `Delete()` | `void` | method Delete |
