<!-- SEElectricalConnector (SEElectricalConnector.tlb) -->
[SEElectricalConnector](README.md) / ISEElectricalConnector

## ISEElectricalConnector

*interface* · `{A0D23B93-1494-31CA-A846-19510A39C67C}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `StartSEElectricalConnection(strUrl As String, [in,out] nErrorCode As Long*)` | `Boolean` |  |
| `CloseSEElectricalConnection([in,out] nErrorCode As Long*)` | `void` |  |
| `SendDataToSEElectrical(strUrl As String, [in,out] nErrorCode As Long*)` | `void` |  |
| `AddOrDeleteURLNamespace(strUrl As String, bAdd As Boolean, [in,out] nErrorCode As Long*)` | `void` |  |
| `OpenSelfHostService([in,out] baseAddress As IUnknown*, [in,out] selfHostObj As IUnknown*, [in,out] nErrorCode As Long*)` | `Boolean` |  |
| `CheckWebServiceStatus(strUrl As String, [in,out] nErrorCode As Long*)` | `void` |  |
