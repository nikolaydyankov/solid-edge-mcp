<!-- InsightConnect (iCnct.tlb) -->
[InsightConnect](README.md) / IVMApp

## IVMApp

*dispinterface* · `{8C8AB271-4A57-4CF6-BFA1-4D22C3139678}`

View And Markup Application

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` |  |  |
| `Parent` | `Object` |  |  |
| `Visible` | `Long` |  |  |
| `DisplayAlerts` | `Long` |  |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OpenFileInVMFromAutomation(bstrPCFFileName As String)` | `Long` |  |
| `CreatePCFFor3Dfile(bstrPCFFileName As String, bStoreViewData As Boolean, bstrPCFFilePathTobeCreated As String)` | `Long` |  |
| `CreatePCFFor3DFileWithPermissionsPassword(bstrFileName As String, bStoreViewData As Boolean, bstrPCFFilePathTobeCreated As String, pcfFilePermissions As PCFFilePermission, bstrPCFFilePassword As String)` | `Long` |  |
| `Quit()` | `void` |  |
| `SendMailToRecipient(bstrInputFileName As String, bstrInputFilePassword As String, recipientAddress As String, bAttachment As Long, bstrPCFFilePathTobeCreated As String, bRemoveGeometry As Long, pcfFilePermissions As PCFFilePermission, bstrPCFFilePassword As String, bstrSubject As String, bstrMessageBody As String)` | `String` |  |
| `SetInsightATPRunning(bRunningInsightATP As Variant)` | `Long` |  |
| `SetInsightATPInfo(bstrLevel1 As String, bstrATPClassName As String, bstrATPName As String, bRunningInsightATP As Variant)` | `Long` |  |
