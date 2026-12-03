<!-- SE3DTRANSLib (SE3Dtrans.tlb) -->
[SE3DTRANSLib](README.md) / IStep3D

## IStep3D

*interface* · `{98DB0011-F098-45BE-98B4-C6AD1324406A}`

IStep3D Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Import(pTransUnk As IUnknown, bIsPart As Long, bIsBulk As Long, bstrConfigFile As String, bstrForeignFile As String, bstrIntermediateFile As String, bstrLogFile As String)` | `void` | method Import |
| `Export(pTransUnk As IUnknown, bIsPart As Long, bIsBulk As Long, bstrConfigFile As String, bstrForeignFile As String, bstrIntermediateFile As String, bstrLogFile As String)` | `void` | method Export |
| `GetPID(iPID As Int*)` | `void` | method GetPID |
