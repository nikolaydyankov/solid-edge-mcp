<!-- StructureEditor (StructureEditor.tlb) -->
[StructureEditor](README.md) / ISEECStructureEditorATP

## ISEECStructureEditorATP

*dispinterface* · `{4118A328-2720-4107-9757-374178390133}`

SEEC Structure Editor ATP Object

### Methods

| Signature | Returns | Description |
|---|---|---|
| `WriteStructureEditorDevLog(bstrLogMessage As String)` | `Long` |  |
| `GetStructureEditorTALLogFileName([out] bstrTALLogFileName As String*)` | `Long` |  |
| `SetStructureEditorATPRunning(bMode As Boolean)` | `Long` |  |
| `SetStructureEditorATPInfo(bstrATPClassName As String, bstrATPName As String, lATPId As Long)` | `Long` |  |
| `SetFolderCellToNewStuff()` | `Long` |  |
| `SetDataIntoCell(bstrItemId As String, bstrItemRev As String, bstrFileName As String, bstrPropName As String, bstrPropVal As String)` | `Long` |  |
| `SetCrashStructureEditorMacroFileName(bstrFileName As String)` | `Long` |  |
| `SetCrashStructureEditorMicroFileName(bstrFileName As String)` | `Long` |  |
| `VerifyBOMForReplace([out] bstrErrorMessage As String*)` | `Long` |  |
| `SetMessageForSmartCode(pvarListOfMessages As Variant*)` | `Long` |  |
| `SetValuesForSmartCode(pvarListOfValues As Variant*)` | `Long` |  |
| `ShowFileOpenDialog()` | `Long` |  |
