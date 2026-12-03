<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Insight

## Insight

*dispinterface* · `{738B5227-09F9-4B9E-A2EB-C27C04D954F3}`

Insight Automation Object

### Methods

| Signature | Returns | Description |
|---|---|---|
| `DownloadDocumentFromServer(DocumentToDownLoadFromServer As String, DocumentAccessMode As DocumentAccess, [out] LocalPath As String*, [GetLatestDocuments As Variant], [ProcessIndirectDocuments As Variant], [RevisionRuleOption As Variant], [StopFileOpenIfRevisionRuleNotApplicable As Variant])` | `void` |  |
| `ImportDocumentsToServer(NumberOfDocumentsFoldersToImport As Long, ListOfDocumentsFoldersToImport As Variant, ImportLocation As String, TypeOfUpload As UploadType, CheckInOption As CheckInOptions)` | `void` |  |
| `UploadDocumentsToServer(NumberOfDocumentsToUpload As Long, DocumentsToUpload As Variant)` | `void` |  |
| `ExportDocumentsFromServer(NumberOfDocumentsToExport As Long, ListOfDocumentsToExport As Variant, ExportToLocation As String, SetDocToReadOnly As Boolean, OverWriteOption As OverWriteFilesOption)` | `void` |  |
| `DeleteDocumentsFromServer(NumberOfDocumentsToBeDeleted As Long, ListOfDocumentsToBeDeleted As Variant, [out] NumberOfSuccessfullyDeletedDocuments As Long*, [out] SuccessfullyDeletedDocuments As Variant*)` | `void` |  |
| `FindWhereUsedOnServer(NumberOfProperties As Long, ListOfProperties As Variant, NumberOfSharePointDirectories As Long, ListOfSharePointDirectories As Variant, NumberOfDocuments As Long, ListOfDocumentsForWhereUsed As Variant, [out] NumberOfUserFiles As Long*, [out] DocumentsUsedByList As Variant*, [TypeOfSearch As Variant])` | `void` |  |
| `CheckOutDocumentsFromServer(NumberOfDocumentsToCheckOutFromServer As Long, ListOfDocumentsToCheckOutFromServer As Variant)` | `void` |  |
| `CheckInDocumentsToServer(NumberOfDocumentsToCheckInToServer As Long, ListOfDocumentsToCheckInFromServer As Variant, [FailIfDocumentsOpenInSolidEdge As Variant])` | `void` |  |
| `UndoCheckOutDocumentsFromServer(NumberOfDocumentsToUndoCheckOutFromServer As Long, ListOfDocumentsToUndoCheckOutFromServer As Variant)` | `void` |  |
| `ShowRevisionsForServerDocument(DocumentNameToShowRevisions As String, [out] NumberOfRevisions As Long*, [out] DocumentNamesOfRevisions As Variant*)` | `void` |  |
| `GetRevisedFrom(RevisedDocumentName As String, [out] RevisedFromDocument As String*)` | `void` |  |
| `SetInsightUserNamePassword(WorkspaceUrl As String, UserName As String, Password As String, DomainName As String)` | `void` |  |
| `GetLastInsightTransactionMessages([out] TransactionString As String*, [out] NumberOfDocuments As Long*, [out] ListofDocumentNamesWithPath As Variant*, [out] ListofMessages As Variant*, [out] ListofSeverityCodes As Variant*)` | `void` |  |
| `GetOutOfDateDocuments([out] NumberOfOutOfDateDocuments As Long*, ListOfOutOfDateDocuments As Variant*)` | `void` |  |
| `ClearCache()` | `void` |  |
| `DeleteDocumentsFromCache(NumberOfDocumentsToBeDeletedFromCache As Long, ListOfDocumentsToBeDeletedFromCache As Variant, [out] NumberOfNotDeletedDocuments As Long*, [out] ListOfNotDeletedDocuments As Variant*)` | `void` |  |
| `PutUserNameAndPasswordIntoCache(WorkspaceUrl As String)` | `void` |  |
| `EnableDeveloperLog(bCreateFlag As Boolean)` | `void` |  |
| `SynchronizeDocumentsInCache(NumberOfDocumentsToBeSynchronizedWithServer As Long, ListOfDocumentsInCacheToBeSynchronized As Variant)` | `void` |  |
| `SynchronizeAllDocumentsInCache()` | `void` |  |
| `CheckInAllCheckedOutDocumentsInCache()` | `void` |  |
| `GetFilePropertiesFromServer(NumberOfFilesToBeQueriedForProperties As Long, FileUrlsList As Variant, NumberOfPropertiesTobeQueried As Long, PropertyUrisList As Variant, [out] numberOfPropertiesValues As Long*, [out] PropertyValueList As Variant*)` | `void` |  |
| `MoveDocumentsThroughWorkFlow(Filename As String, newstatus As DocumentStatus, [NumberOfDraftFiles As Variant], [draftFileList As Variant], [draftFileStatusList As Variant], [NumberOfRevisionFiles As Variant], [revisionFileList As Variant], [RevisionFileStatusList As Variant])` | `void` |  |
| `MoveAllDocumentsThroughWorkFlow(Filename As String, newstatus As DocumentStatus)` | `void` |  |
| `GetSharePointServerType(Filename As String, [out] SPServerType As SPServerType*, [bProcessChecks As Variant*])` | `void` |  |
| `FileExists(FileUrl As String, [out] bFileExists As Boolean*)` | `void` |  |
| `CreateFolder(numberOfFoldersToCreate As Long, varListOfFoldersToCreate As Variant)` | `void` |  |
| `DeleteFolder(NumberOfDocumentsToBeDeleted As Long, varlistOfFilesToDelete As Variant, [out] NumberOfSuccessfullyDeletedDocuments As Long*, [out] listOfFoldersSuccessfullyDeleted As Variant*)` | `void` |  |
| `FolderExists(bstrFolderName As String, [out] bFolderExists As Boolean*)` | `void` |  |
| `GetDirs(ParentUrl As String, [out] numberOfSubFoldersFound As Long*, [out] ListOfSubFoldersFound As Variant*)` | `void` |  |
| `GetFiles(ParentUrl As String, [out] numberOfFilesFound As Long*, [out] ListOfFilesFound As Variant*, [FileFilter As Variant])` | `void` |  |
| `DoesUserHaveAdminRights(FileOrFolderUrl As String, UserName As String, [out] bUserHasAdminRights As Boolean*)` | `void` |  |
| `IsInsightSupported([out] bInsightIsSupported As Boolean*)` | `void` |  |
| `IsFileCheckedOut(FileUrl As String, [out] bFileIsCheckedOut As Boolean*, [out] UserName As String*)` | `void` |  |
| `GetCachePath(numberOfFilesToGetPathFor As Long, varListOfFilePaths As Variant, [out] numberOfFilesReturned As Long*, [out] varListOfFilesContainingCachePaths As Variant*)` | `void` |  |
| `GetUserRole(FileOrFolderUrl As String, UserName As String, [out] UserRole As String*)` | `void` |  |
| `GetDocState(UrlToGetStateFor As String, [out] docState As Variant*)` | `void` |  |
| `CheckSupport(ServerUrl As String, [out] bSPSIsSupported As Boolean*)` | `void` |  |
| `GetUserRights(FileOrFolderUrl As String, [out] UserRights As InsightSPUserRights*)` | `void` |  |
| `GetIndirectFilesTree(containerFileName As String, [out] pIndirectFilesTree As Variant*)` | `void` |  |
| `UsePathAsDefaultFolderMapPath(WorkspaceUrl As String)` | `void` |  |
| `RemoveAllFilesFromRecycleBin(bstrDocLibUrl As String)` | `void` |  |
| `RestoreAllFilesFromRecycleBin(bstrDocLibUrl As String)` | `void` |  |
| `DownloadDocumentFromServerWithAllLinks(DocumentToDownLoadFromServer As String, DocumentAccessMode As DocumentAccess, [out] LocalPath As String*, [GetLatestDocuments As Variant], [ProcessIndirectDocuments As Variant], [RevisionRuleOption As Variant], [StopFileOpenIfRevisionRuleNotApplicable As Variant])` | `void` |  |
| `SetInsightATPRunning(bRunningInsightATP As Boolean)` | `void` |  |
| `SetInsightATPInfo(bstrATPLevel1 As String, bstrATPClassName As String, bstrATPName As String, ATPId As Long)` | `void` |  |
| `ValidateDocsOnLCA(bstrInputURL As String, numberOfDocumentstoValidate As Long, varlistOfDocsToValidate As Variant, bstrInputData As String)` | `void` |  |
| `IsVersioningEnabledForTheInputDocLib(docLibName As String, [out] pbIsVersioningOnForTheInputDocLib As Boolean*)` | `void` |  |
| `IsFileCheckedOutToSameUser(filePath As String, UserName As String, Password As String, [out] checkedoutby As String*, [UpdateCache As Boolean])` | `void` | checks if the file is checked out to same user |
| `IsDocumentLibraryContainsRequiredProperty(docLibName As String, [out] pbIsRequiredPropertyExist As Boolean*)` | `void` |  |
| `SetInsightOfflineMode(bOfflineModeVal As Boolean)` | `void` |  |
| `DisplayPropertyManagerDlg(bstrFilename As String)` | `void` |  |
| `GetCookieData(bstrFilename As String, valCookieDataToGet As CookieDataToGet, [out] varRevisionRule As RevisionRuleType*)` | `void` | Get the data asked from cookie file |
| `SetFilePropertiesOnServer(bstrInputURL As String, NumberOfPropertiesToSet As Long, PropertyUrIList As Variant, PropertyValueList As Variant)` | `void` | Set the input file property values for the managed file on the SharePoint Server |
| `ISDocumentParserEnabled(bstrInputURL As String, [out] bDocParserEnabled As Boolean*)` | `void` | Check whether the Document Parser is installed on the SharePoint Server |
| `GetLWFPathForUrl(bstrUrl As String, [out] bstrLWFPath As String*)` | `void` | Returns the local working folder path for a insight managed document URL |
| `DisplaySEPackNGoDlg(bstrFilename As String)` | `void` | Runs the Pack-N-Go command for the input filename already open in Solid Edge OR Design Manager. |
