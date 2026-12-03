<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMAddin

## IDDMAddin

*dispinterface* · `{AE1C6E7C-43D6-11D5-BFB4-009027DFCC3E}`

IDDMAddin Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ActiveAssembly` | `Object` | read-only | property ActiveAssembly |
| `ProductID` | [DDMProductId](enums.md#ddmproductid) | read-only | property ProductID |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `RegisterAddIn(pVal As Object)` | `void` | method RegisterAddIn |
| `UnregisterAddIn(pVal As Object)` | `void` | method UnregisterAddIn |
| `FireEvent(event As Int)` | `void` | method FireEvent |
| `FireEventBStr(event As Int, str As String)` | `void` | method FireEventBStr |
| `FireEventDispatch(event As Int, ptr As Object)` | `void` | method FireEventDispatch |
| `FireEventLong(event As Int, val As Long)` | `void` | method FireEventLong |
| `ReserveCommandIDs(numids As Long)` | `Long` | method ReserveCommandIDs |
| `GetCADInterface()` | `Object` | method GetCADInterface |
| `ShowWelcomeScreen()` | `Long` | method ShowWelcomeScreen |
| `SaveMessageWindowText(fileName As String)` | `void` | method SaveMessageWindowText |
| `TestDialogBox(dlgID As Long, fName As String)` | `void` | method TestDialogBox |
| `SetLanguage(lang As String)` | `void` | method SetLanguage |
| `TestPropertyPage(pageID As Long, fName As String)` | `void` | method TestPropertyPage |
| `TestEntityDialogs(iType As DDMDlgTestTypes, fName As String)` | `void` | method TestEntityDialogs |
