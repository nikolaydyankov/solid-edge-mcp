<!-- StructureEditor (StructureEditor.tlb) -->
[StructureEditor](README.md) / ISEECStructureEditor

## ISEECStructureEditor

*dispinterface* · `{63CDA93E-2B12-423F-9071-D8202335244F}`

SEEC Structure Editor Object

### Methods

| Signature | Returns | Description |
|---|---|---|
| `ValidateLogin(bstrUserName As String, bstrUserPassword As String, bstrUserGroup As String, bstrUserRole As String, bstrDBUrl As String)` | `Long` |  |
| `Open(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrFolderName As String)` | `Long` |  |
| `SetSaveAsAll()` | `Long` |  |
| `SetSaveAsSelected(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String)` | `Long` |  |
| `SetReviseAll()` | `Long` |  |
| `SetReviseSelected(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, [szPrntItemId As String], [szPrntItemRev As String], [szPrntDataSetFileName As String])` | `Long` |  |
| `AssignAll()` | `Long` |  |
| `PerformActions()` | `Long` |  |
| `ClearAllActions()` | `Long` |  |
| `Close()` | `Long` |  |
| `SetReplaceSelected(bstrSourceItemId As String, bstrSourceItemRev As String, bstrSourceDataSetFileName As String, bstrTargetItemId As String, bstrTargetItemRev As String, bstrTargetDataSetFileName As String, bstrRevisionRule As String, bstrParentItemId As String, bstrParentItemRev As String, bstrParentDataSetFileName As String, bstrSrcFOAMemberName As String, bstrTgtFOAMemberName As String)` | `Long` |  |
| `GetProjectsForLoggedInUser([out] pvarListOfProjects As Variant*)` | `Long` |  |
| `GetProjectsForGivenItemID(bstrItemId As String, [out] pvarListOfProjects As Variant*)` | `Long` |  |
| `AddItemToGivenProjects(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrUserProjects As String)` | `Long` |  |
| `AddExistingItem(szItemId As String, szItemRev As String, szDataSetFileName As String, szItemIdToBeAdded As String, szItemRevToBeAdded As String, szDataSetFileNameToBeAdded As String, szRevisionRule As String)` | `Long` |  |
| `AddNewItem(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String)` | `Long` |  |
| `RemoveItem(szPrntItemId As String, szPrntItemRev As String, szPrntDataSetFileName As String, szItemIdToBeRemoved As String, szTgtItemRevToBeRemoved As String, szTgtDataSetFileNameToBeRemoved As String)` | `Long` |  |
| `CreateRootNewItem()` | `Long` |  |
| `AddItemInMultipleFiles(pVarListOfParentItemsInfo As Variant*, szItemIdToBeAdded As String, szItemRevToBeAdded As String, szDataSetFileNameToBeAdded As String, szRevisionRule As String)` | `Long` |  |
| `SetSaveAsSpecificOccurrence(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, szPrntItemId As String, szPrntItemRev As String, szPrntDataSetFileName As String)` | `Long` |  |
| `ClearCache()` | `Long` |  |
| `DeleteFilesFromCache(pVarListOfFilesToBeDeleted As Variant*)` | `Long` |  |
| `RunTeamcenterValidation([out] pvarListOfErrors As Variant*, [out] pvarListOfWarnings As Variant*)` | `Long` |  |
| `SetDataIntoAllCells(bstrPropName As String, bstrPropVal As String)` | `Long` |  |
| `SetFolderIntoAllCells(bstrFolderPath As String)` | `Long` |  |
| `SetDataIntoSingleCell(bstrItemId As String, bstrItemRev As String, bstrFileName As String, bstrPropName As String, bstrPropVal As String)` | `Long` |  |
| `GetFileDataFromAllRow([out] pVarListOfParentItemsInfo As Variant*)` | `Long` |  |
| `GetPropertyDataFromSourceGridWithRelatedDraft(pVarColumnList As Variant*, [out] pVarListFileInfoAndProperties As Variant*)` | `Long` |  |
| `SetFilePropertiesIntoTargetGrid(szItemId As LPWSTR, szItemRev As LPWSTR, szFileName As LPWSTR, pVarFileProps As Variant*)` | `Long` |  |
| `GetXMLDocumentForSourceGrid([out] ppXMLDataDispatch As Object*)` | `Long` |  |
| `ValidateLogin_TCCS(bstrUserName As String, bstrUserPassword As String, bstrUserGroup As String, bstrUserRole As String, bstrDBUrl As String, bstrDBDesc As String)` | `Long` |  |
