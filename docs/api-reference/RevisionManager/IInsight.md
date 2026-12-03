<!-- RevisionManager (RevMgr.tlb) -->
[RevisionManager](README.md) / IInsight

## IInsight

*dispinterface* · `{B7FEABBF-8E2A-4FFB-B53B-20FBB7E0F6E2}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `DownloadDocumentFromServer(FileToDownLoadFromServer As String, FileAccessMode As DocumentAccess, [out] LocalPath As String*, [GetLatestDocuments As Variant], [ProcessIndirectDocuments As Variant], [RevisionRuleOption As Variant], [StopFileOpenIfRevisionRuleNotApplicable As Variant])` | `Long` |  |
| `ImportDocumentsToServer(NumberOfDocumentsFoldersToImport As Long, ListOfDocumentsFoldersToImport As Variant, ImportLocation As String, TypeOfUpload As UploadType, CheckInOption As CheckInOptions)` | `Long` |  |
| `UploadDocumentsToServer(NumberOfDocumentsToUpload As Long, DocumentsToUpload As Variant)` | `Long` |  |
| `ExportDocumentsFromServer(NumberOfDocumentsToExport As Long, ListOfDocumentsToExport As Variant, ExportToLocation As String, SetDocToReadOnly As Boolean, OverWriteOption As OverWriteFilesOption)` | `Long` |  |
| `DeleteDocumentsFromServer(NumberOfDocumentsToBeDeleted As Long, ListOfDocumentsToBeDeleted As Variant, [out] NumberOfSuccessfullyDeletedDocuments As Long*, [out] SuccessfullyDeletedDocuments As Variant*)` | `Long` |  |
| `FindWhereUsedOnServer(NumberOfProperties As Long, ListOfProperties As Variant, NumberOfSharePointDirectories As Long, ListOfSharePointDirectories As Variant, NumberOfDocuments As Long, ListOfDocumentsForWhereUsed As Variant, [out] NumberOfUserFiles As Long*, [out] DocumentsUsedByList As Variant*, [TypeOfSearch As Variant])` | `Long` |  |
| `CheckOutDocumentsFromServer(NumberOfDocumentsToCheckOutFromServer As Long, ListOfDocumentsToCheckOutFromServer As Variant)` | `Long` |  |
| `CheckInDocumentsToServer(NumberOfDocumentsToCheckInToServer As Long, ListOfDocumentsToCheckInFromServer As Variant, [FailIfDocumentsOpenInSolidEdge As Variant])` | `Long` |  |
| `UndoCheckOutDocumentsFromServer(NumberOfDocumentsToUndoCheckOutFromServer As Long, ListOfDocumentsToUndoCheckOutFromServer As Variant)` | `Long` |  |
| `ShowRevisionsForServerDocuments(DocumentNameToShowRevisions As String, [out] NumberOfRevisions As Long*, [out] DocumentNamesOfRevisions As Variant*)` | `Long` |  |
| `GetRevisedFrom(RevisedDocumentName As String, [out] RevisedFromDocument As String*)` | `Long` |  |
| `SetInsightUserNamePassword(WorkspaceUrl As String, UserName As String, Password As String, DomainName As String)` | `Long` |  |
| `GetLastInsightTransactionMessages([out] TransactionString As String*, [out] NumberOfDocuments As Long*, [out] ListofDocumentNamesWithPath As Variant*, [out] ListofMessages As Variant*, [out] ListofSeverityCodes As Variant*)` | `Long` |  |
| `GetOutOfDateDocuments([out] NumberOfOutOfDateDocuments As Long*, ListOfOutOfDateDocuments As Variant*)` | `Long` |  |
| `ClearCache()` | `Long` |  |
| `DeleteDocumentsFromCache([out] NumberOFDocumentsToBeDeletedFromCache As Long*, ListOfDocumentsToBeDeletedFromCache As Variant, [out] NumberOfNotDeletedDocuments As Long*, [out] ListOfNotDeletedDocuments As Variant*)` | `Long` |  |
| `PutUserNameAndPasswordIntoCache(WorkspaceUrl As String)` | `Long` |  |
| `EnableDeveloperLog(bCreateFlag As Variant)` | `Long` |  |
| `SynchronizeDocumentsInCache(NumberOfDocumentsToBeSynchronizedWithServer As Long, ListOfDocumentsInCacheToBeSynchronized As Variant)` | `Long` |  |
| `SynchronizeAllDocumentsInCache()` | `Long` |  |
| `CheckInAllCheckedOutDocumentsInCache()` | `Long` |  |
| `GetFilePropertiesFromServer(NumberOfFilesToBeQueriedForProperties As Long, FileUrlsList As Variant, NumberOfPropertiesTobeQueried As Long, PropertyUrisList As Variant, [out] numberOfPropertiesValues As Long*, [out] PropertyValueList As Variant*)` | `Long` |  |
| `MoveDocumentsThroughWorkFlow(FileName As String, newstatus As DocumentStatus, [NumberOfDraftFiles As Variant], [draftFileList As Variant], [draftFileStatusList As Variant], [NumberOfRevisionFiles As Variant], [revisionFileList As Variant], [RevisionFileStatusList As Variant])` | `Long` |  |
| `MoveAllDocumentsThroughWorkFlow(FileName As String, newstatus As DocumentStatus)` | `Long` |  |
| `GetSharePointServerType(FileName As String, SPServerType As SPServerType*, [bProcessChecks As Variant*])` | `Long` |  |
| `FileExists(FileUrl As String, [out] bFileExists As Boolean*)` | `Long` |  |
| `CopyFiles(FileName As String, FilesToBeCopy As Variant, DestinationPathsOfCopiedFiles As Variant)` | `Long` |  |
| `RenameFiles(FilesToBeRenamed As Variant, DestinationPathsOfRenamedFiles As Variant)` | `Long` |  |
| `ReviseFiles(FileName As String, FilesToBeRevised As Variant, DestinationPathsOfRevisedFiles As Variant)` | `Long` |  |
| `GetIndirectFiles(FileName As String, [out] pIndirectFilesList As Variant*)` | `Long` |  |
| `CreateFolder(numberOfFoldersToCreate As Long, ListOfFoldersToCreate As Variant)` | `Long` |  |
| `DeleteFolder(NumberOfDocumentsToBeDeleted As Long, listOfFilesToDelete As Variant, [out] NumberOfSuccessfullyDeletedDocuments As Long*, [out] listOfFileSuccessfullyDeleted As Variant*)` | `Long` |  |
| `FolderExists(bstrFolderName As String, [out] bFolderExists As Boolean*)` | `Long` |  |
| `GetDirs(ParentUrl As String, [out] numberOfSubFoldersFound As Long*, [out] ListOfSubFoldersFound As Variant*)` | `Long` |  |
| `GetFiles(ParentUrl As String, [out] numberOfFilesFound As Long*, [out] ListOfFilesFound As Variant*, [FileFilter As Variant])` | `Long` |  |
| `DoesUserHaveAdminRights(FileOrFolderUrl As String, UserName As String, [out] bUserHasAdminRights As Boolean*)` | `Long` |  |
| `IsInsightSupported([out] bInsightIsSupported As Boolean*)` | `Long` |  |
| `IsFileCheckedOut(FileUrl As String, [out] bFileIsCheckedOut As Boolean*, [out] UserName As String*)` | `Long` |  |
| `GetCachePath(numberOfFilesToGetPathFor As Long, ListOfFilePaths As Variant, [out] numberOfFilesReturned As Long*, [out] ListOfFilesContainingCachePaths As Variant*)` | `Long` |  |
| `GetUserRole(FileOrFolderUrl As String, UserName As String, [out] UserRole As String*)` | `Long` |  |
| `GetDocState(UrlToGetStateFor As String, [out] docState As Variant*)` | `Long` |  |
| `CheckSupport(ServerUrl As String, [out] bSPSIsSupported As Boolean*)` | `Long` |  |
| `GetUserRights(FileOrFolderUrl As String, [out] UserRights As InsightSPUserRights*)` | `Long` |  |
| `GetIndirectFilesTree(containerFileName As String, [out] pIndirectFilesTree As Variant*)` | `Long` |  |
| `UsePathAsDefaultFolderMapPath(TargetWorkspaceUrl As String)` | `Long` |  |
| `RemoveAllFilesFromRecycleBin(bstrDocLibUrl As String)` | `Long` |  |
| `RestoreAllFilesFromRecycleBin(bstrDocLibUrl As String)` | `Long` |  |
| `DownloadDocumentFromServerWithAllLinks(FileToDownLoadFromServer As String, FileAccessMode As DocumentAccess, [out] LocalPath As String*, [GetLatestDocuments As Variant], [ProcessIndirectDocuments As Variant], [RevisionRuleOption As Variant], [StopFileOpenIfRevisionRuleNotApplicable As Variant])` | `Long` |  |
| `SetInsightATPRunning(bRunningInsightATP As Variant)` | `Long` |  |
| `SetInsightATPInfo(bstrLevel1 As String, bstrATPClassName As String, bstrATPName As String, bRunningInsightATP As Variant)` | `Long` |  |
| `ValidateDocsOnLCA(bstrInputURL As String, numberOfDocumentstoValidate As Long, varlistOfDocsToValidate As Variant, bstrInputData As String)` | `Long` |  |
| `IsVersioningEnabledForTheInputDocLib(docLibName As String, [out] pbIsVersioningOnForTheInputDocLib As Boolean*)` | `Long` |  |
| `IsDocumentLibraryContainsRequiredProperty(docLibName As String, [out] pbIsRequiredPropertyExist As Boolean*)` | `Long` |  |
| `SetInsightOfflineMode(bOfflineModeVal As Variant)` | `Long` |  |
| `DisplayPropertyManagerDlg(bstrFileName As String)` | `Long` |  |
| `GetCookieData(bstrFileName As String, valCookieDataToGet As CookieDataToGet, [out] varRevisionRule As RevisionRuleType*)` | `Long` |  |
| `SetFilePropertiesOnServer(bstrInputURL As String, NumberOfPropertiesToSet As Long, PropertyUrIList As Variant, PropertyValueList As Variant)` | `Long` |  |
| `ISDocumentParserEnabled(bstrInputURL As String, [out] bDocParserEnabled As Boolean*)` | `Long` |  |
| `CopyFilesWithDocAndRevisionNo(FileName As String, FilesToBeCopy As Variant, DestinationPathsOfCopiedFiles As Variant, DocumentNumbers As Variant, RevisionNumbers As Variant)` | `Long` |  |
| `DisplaySEPackNGoDlg(bstrFileName As String)` | `Long` |  |
