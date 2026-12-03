<!-- DesignManager (DesMgr.tlb) -->
[DesignManager](README.md) / IDMgrApp

## IDMgrApp

*dispinterface* · `{B885CA13-186B-41BA-8432-510A107D569D}`

Design Manager Application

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
| `Quit()` | `void` |  |
| `SEAdminUpdate()` | `Long` |  |
| `GetCreatedSEFileVersion(bstrFileName As String, [out] pCreatedSEFileVersion As Long*)` | `Long` |  |
| `GetSavedSEFileVersion(bstrFileName As String, [out] pSavedSEFileVersion As Long*)` | `Long` |  |
| `SetInterPartLinkOption(enumInterPartLinkOption As InterPartLinkOption)` | `Long` |  |
| `FindWhereUsedDocuments(DocumentPathName As Variant, [out] DocumentsUsedByList As Variant*)` | `Object` |  |
| `MakeColumnsVisible(ListOfColumnNames As Variant)` | `void` |  |
| `SetValueInGrid(bstrInputFileName As String, bstrInputColumnName As String, bstrInputColumnValue As Variant)` | `void` |  |
| `FindDuplicates(ListOfInputFileNames As Variant, ListOfFilesToReplace As Variant)` | `Long` |  |
| `GetRevisionLinkInfo(bstrFilePath As String, [out] varRevisionRoot As Variant*, [out] varRevisedFrom As Variant*)` | `void` |  |
| `CreateOrUpdateRevisionLinks(bstrInputFileName As String, bstrRevisedFromFileName As String, bstrRevisionRootFileName As String)` | `Long` |  |
| `DeleteRevisionLinkInfo(bstrInputFileName As String)` | `Long` |  |
| `PerformWhereUsedinGrid(ListOfInputFileNames As Variant)` | `Long` |  |
| `GetNextDocumentNumbers(countOfFiles As Long, [out] pVarPrefix As Variant*, [out] pVarDocNumbs As Variant*)` | `Long` |  |
| `OpenFileInDesignManager(FileName As String)` | `Object` |  |
| `SetAction(nFileCount As Long, ListOfInputFileNames As Variant, ListOfInputActions As Variant, [ListOfNewFileNames As Variant], [NewFilePathForAllFiles As Variant])` | `Long` |  |
| `SetActionForAllFiles(ActionToSet As DesignManagerAction, NewFilePathForAllFiles As String)` | `Long` |  |
| `PerformAction()` | `Long` |  |
| `IncrementName()` | `void` |  |
| `GetFileAndPropertyDataFromGrid([out] pVarListFileInfoAndProperties As Variant*)` | `Long` |  |
| `SetFilePropertyDataToGrid(bstrFileName As String, vtFilePropInfo As Variant*)` | `Long` |  |
| `JDsnMgrCheckRegDebugEntryDWORDEx(bstrRegKeyName As String, lDefaultValue As Long, bCreate As Boolean, bUpdate As Boolean, [out] RegKeyValue As Long*)` | `void` |  |
