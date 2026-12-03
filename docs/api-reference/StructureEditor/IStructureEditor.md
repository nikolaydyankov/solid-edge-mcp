<!-- StructureEditor (StructureEditor.tlb) -->
[StructureEditor](README.md) / IStructureEditor

## IStructureEditor

*dispinterface* · `{E49F21BD-C7B8-4DEA-83E6-F9642F20D088}`

Structure Editor Application

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `SEECStructureEditor` | `Object` | read-only |  |
| `SEECStructureEditorATP` | `Object` | read-only |  |
| `Application` | `Object` |  |  |
| `Parent` | `Object` |  |  |
| `Visible` | `Long` |  |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Quit()` | `void` |  |
| `SetDisplayAlerts(bDisplayAlerts As Boolean)` | `Long` |  |
| `GetDisplayAlerts([out] bDisplayAlerts As Boolean*)` | `Long` |  |
| `SetBOMViewInCombo(bstrBOMView As LPWSTR)` | `Long` |  |
| `GetBOMViewSetInCombo([out] pbstBOMView As String*)` | `Long` |  |
