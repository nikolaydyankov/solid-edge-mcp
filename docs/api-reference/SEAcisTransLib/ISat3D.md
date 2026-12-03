<!-- SEAcisTransLib (SEAcisTrans.tlb) -->
[SEAcisTransLib](README.md) / ISat3D

## ISat3D

*interface* · `{8D03FCAA-4040-4406-BDC5-03A03CE87FEA}`

ISat3D Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Import(pTransUnk As IUnknown, bIsPart As Long, bIsBulk As Long, bstrConfigFile As String, bstrForeignFile As String, bstrIntermediateFile As String, bstrLogFile As String)` | `void` | method Import |
| `Export(pTransUnk As IUnknown, bIsPart As Long, bIsBulk As Long, bstrConfigFile As String, bstrForeignFile As String, bstrIntermediateFile As String, bstrLogFile As String)` | `void` | method Export |
| `GetPID(iPID As Int*)` | `void` | method GetPID |
