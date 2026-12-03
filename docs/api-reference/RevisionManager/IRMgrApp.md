<!-- RevisionManager (RevMgr.tlb) -->
[RevisionManager](README.md) / IRMgrApp

## IRMgrApp

*dispinterface* · `{DF778D1B-0AA4-11D1-BC6E-0800360E1E02}`

Revision Manager Application

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `WhereUsedCriteria(Filter As Variant, SearchSubDirectories As Variant)` | `String` | read/write |  |
| `Insight` | `Object` | read-only |  |
| `PropertySets` | `Object` | read-only |  |
| `Application` | `Object` |  |  |
| `Parent` | `Object` |  |  |
| `DisplayAlerts` | `Long` |  |  |
| `LinkMgmtFileName` | `String` |  |  |
| `LogFilesDirectory` | `String` |  |  |
| `Visible` | `Long` |  |  |
| `ResolveLink` | `Long` |  |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Open(FileName As String, [RevisionRuleOption As Variant], [StopFileOpenIfRevisionRuleNotApplicable As Variant])` | `Object` |  |
| `FindWhereUsed([DocumentPathName As Variant])` | `Object` |  |
| `FindDuplicateDocuments(ListOfFoldersOrFiles As Variant, [bProcessSubFolders As Variant], [bProcessAssemblyDocuments As Variant], [bProcessDraftDocuments As Variant], [bProcessPartDocuments As Variant], [bProcessWeldmentDocuments As Variant], [bProcessSheetMetalDocuments As Variant], [[out] DetailLogFile As Variant*], [[out] SummaryLogFile As Variant*])` | `Long` |  |
| `FindBrokenLinks([ListOfFoldersOrFiles As Variant], [InputTextFileName As Variant], [bProcessSubFolders As Variant], [bProcessAssemblyDocuments As Variant], [bProcessDraftDocuments As Variant], [bProcessPartDocuments As Variant], [bProcessWeldmentDocuments As Variant], [bProcessSheetMetalDocuments As Variant], [[out] DetailLogFile As Variant*], [[out] SummaryLogFile As Variant*])` | `Long` |  |
| `RedefineLinks(CurrentLinkStr As String, RedefineLinkStr As String, [ListOfFoldersOrFiles As Variant], [InputTextFileName As Variant], [bProcessSubFolders As Variant], [bReplaceIfFileExists As Variant], [bProcessAssemblyDocuments As Variant], [bProcessDraftDocuments As Variant], [bProcessPartDocuments As Variant], [bProcessWeldmentDocuments As Variant], [bProcessSheetMetalDocuments As Variant], [[out] DetailLogFile As Variant*], [[out] ErrorLogFile As Variant*])` | `Long` |  |
| `GetGlobalParameter(Parameter As ApplicationGlobalConstants, [in,out] Value As Variant*)` | `Long` |  |
| `SetGlobalParameter(Parameter As ApplicationGlobalConstants, Value As Variant)` | `Long` |  |
| `FindWhereUsedOnServer(NumberOfProperties As Long, ListOfProperties As Variant, NumberOfSharePointDirectories As Long, ListOfSharePointDirectories As Variant, NumberOfDocuments As Long, ListOfDocumentsForWhereUsed As Variant, [out] NumberOfUserFiles As Long*, [out] DocumentsUsedByList As Variant*, [TypeOfSearch As Variant])` | `Long` |  |
| `SearchDocuments(bUseSearchScope As Boolean, bstrFolders As String, bIncludeSubFolders As Boolean, [out] ListOfFoundDocuments As Variant*, [out] iNumDocsFound As Long*, [varFileFilterOrText As Variant], [PropertyList As Variant], [ConditionList As Variant], [PropertyValueList As Variant], [varNumProps As Variant], [varCheckModified As Variant], [varNumberOfDays As Variant], [[out] ListOfTitles As Variant*], [[out] ListOfSubjects As Variant*], [[out] ListOfModifiedDates As Variant*])` | `Long` |  |
| `SaveDataToPCF(PCFFileName As String, [out] bInvalidPCF As Boolean*)` | `Long` |  |
| `OpenDataFromPCF(PCFFileName As String, [out] bHasData As Boolean*)` | `Long` |  |
| `Quit()` | `void` |  |
| `SEAdminUpdate()` | `Long` |  |
| `GetCreatedSEFileVersion(bstrFileName As String, [out] pCreatedSEFileVersion As Long*)` | `Long` |  |
| `GetSavedSEFileVersion(bstrFileName As String, [out] pSavedSEFileVersion As Long*)` | `Long` |  |
| `CreatePCFFor3Dfile(bstrPCFFileName As String, bStoreViewData As Boolean, bstrPCFFilePathTobeCreated As String)` | `Long` |  |
| `OpenFileInVMThroughAutomation(bstrPCFFileName As String)` | `Long` |  |
| `OpenFileInRevisionManager(FileName As String)` | `Object` |  |
| `SetActionInRevisionManager(nFileCount As Long, ListOfInputFileNames As Variant, ListOfInputActions As Variant, [ListOfNewFileNames As Variant], [NewFilePathForAllFiles As Variant])` | `Long` |  |
| `SetActionForAllFilesInRevisionManager(ActionToSet As RevisionManagerAction, NewFilePathForAllFiles As String)` | `Long` |  |
| `PerformActionInRevisionManager()` | `Long` |  |
| `CreatePCFFor3DFileWithPermissionsPassword(bstrFileName As String, bStoreViewData As Boolean, bstrPCFFilePathTobeCreated As String, PCFFilePermissions As PCFFilePermissions, bstrPCFFilePassword As String)` | `Long` |  |
| `SendMailToRecipient(bstrInputFileName As String, bstrInputFilePassword As String, recipientAddress As String, bAttachment As Long, bstrPCFFilePathTobeCreated As String, bRemoveGeometry As Long, PCFFilePermissions As PCFFilePermissions, bstrPCFFilePassword As String, bstrSubject As String, bstrMessageBody As String)` | `String` |  |
| `SetInterPartLinkOption(enumInterPartLinkOption As InterPartLinkOption)` | `Long` |  |
| `IncrementNameInRevisionManager()` | `void` |  |
| `FindWhereUsedDocuments(DocumentPathName As Variant, [out] DocumentsUsedByList As Variant*)` | `Object` |  |
| `MakeColumnsVisible(ListOfColumnNames As Variant)` | `void` |  |
| `SetValueInGrid(bstrInputFileName As String, bstrInputColumnName As String, bstrInputColumnValue As Variant)` | `void` |  |
| `FindDuplicates(ListOfInputFileNames As Variant, ListOfFilesToReplace As Variant)` | `Long` |  |
| `GetRevisionLinkInfo(bstrFilePath As String, [out] varRevisionRoot As Variant*, [out] varRevisedFrom As Variant*)` | `void` |  |
| `CreateOrUpdateRevisionLinks(bstrInputFileName As String, bstrRevisedFromFileName As String, bstrRevisionRootFileName As String)` | `Long` |  |
| `DeleteRevisionLinkInfo(bstrInputFileName As String)` | `Long` |  |
| `PerformWhereUsedinGrid(ListOfInputFileNames As Variant)` | `Long` |  |
| `GetNextDocumentNumbers(countOfFiles As Long, [out] pVarPrefix As Variant*, [out] pVarDocNumbs As Variant*)` | `Long` |  |
