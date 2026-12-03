<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SolidEdgeInsightXT

## SolidEdgeInsightXT

*dispinterface* · `{51D3FE4D-98AA-4CAB-9070-1DDE81E801F9}`

InsightXT Automation Object.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetPDMCachePath([out] bStrCachePath As String*)` | `void` | Get Cache Path |
| `CheckInDocumentsToInsightXTServer(ppsaFileList As SAFEARRAY(Variant)*, bOnlyUpload As Boolean, bstrUrl As String)` | `void` | CheckIn the Documents to the Server |
| `CheckOutDocumentsFromInsightXTServer(bstrDirctFileItemId As String, bstrDirctFileItemRevId As String, bOnlyDownload As Boolean, [bstrFilename As String], [enumDownloadLevel As DocumentDownloadLevel])` | `void` | Checkout the File from the server |
| `IsInsightXTFileCheckedOut(bstrFilename As String)` | `Int` | Checks Whether File is Checked Out or not |
| `GetDocumentUID(bstrFilename As String, [out] bstrItemId As String*, [out] bstrItemRev As String*)` | `void` | Get the UID of the document |
| `DoesInsightXTFileExists(bstrItemId As String, bstrItemRev As String, [out] bFileExists As Boolean*)` | `void` | Checkes whether the FileExists on the server |
| `GetInsightXTMode([out] bIsInsightXTMode As Boolean*)` | `void` | Returns TRUE/FALSE depending on whether the InsightXT Mode Set or not |
| `SetInsightXTMode(bMode As Boolean)` | `void` | Sets the InsightXT Mode |
| `ValidateLogin(bstrUserName As String, bstrPassword As String, bstrGroup As String, bstrUserRole As String, bstrDBUrl As String)` | `void` | Validates the Login |
| `AssignItemID(bstrItemType As String, [out] bstrItemId As String*, [out] bstrItemRev As String*)` | `void` | Generate the Item ID and Item RevisionID |
| `SESP_GetItemAndRevisionNo(bstrItemContentType As String, bstrItemRevContentType As String, [out] bstrPartno As String*, [out] bstrPartRevno As String*)` | `void` | Generate the Item ID and Item RevisionID |
| `PutItemTypeAsCustomProp(bstrFilename As String, bstrItemType As String)` | `void` | Put Item Type as Custom property |
| `GetDatasetNameFromCookie(bstrFilename As String, [out] bstrDatasetName As String*)` | `void` | Get the Dataset Name of the document |
| `DeleteFilesFromCache(psaCacheFiles As SAFEARRAY(Variant)*)` | `void` | Deletes files in the cache |
| `ImportDocumentsToServer(lnumberOfDocumentsFoldersToImport As Long, psalistOfFilesFoldersToImport As SAFEARRAY(Variant)*, bstrUserName As String, bstrPassword As String, bstrGroup As String, bstrUserRole As String, bstrDBUrl As String, bImportAsPrecise As Boolean, [bPerformOnlyDryRun As Boolean], [bDisplayAlert As Boolean], [bIsFromATP As Boolean], [bIsOverwrite As Boolean], [brestart As Boolean], [bLinkTraversal As Boolean], [bIncludeSubFolders As Boolean], [bstrFolderUID As String*])` | `void` | Import unmanaged files to the server |
| `OnUndoCheckOutDocuments(psaCacheFiles As SAFEARRAY(Variant)*)` | `void` | Undo checkout files in the cache |
| `OnSynchronizeFile(psaSynchFiles As SAFEARRAY(Variant)*, [enumSyncOption As SyncOption])` | `void` | Synchronize files from cache |
| `GetOutOfDateDocuments([out] pvarListOfOutOfDateDocuments As Variant*)` | `void` | Gives the list of outofdate documents |
| `GetUserLogMessages([out] pvarUserLogMessages As Variant*)` | `void` | Gives the list of userlog messages |
| `SaveAsToInsightXT(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrFolderName As String, [out] pvarListOldAndNewItemIDRevsFileNames As Variant*)` | `void` | Save as the file under new item. |
| `ReviseToInsightXT(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrFolderName As String, [out] pvarListOldAndNewItemIDRevsFileNames As Variant*)` | `void` | Create a new revision of a file |
| `OnGetWhereUsedForAutomation(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, [out] pvarListOfWhereUsedDocuments As Variant*)` | `void` | Gives the list of whereused documents |
| `CreateNewProject(bstrProjectName As String)` | `void` | Creates the new project under default cache location |
| `DeleteProject(bstrProjectName As String)` | `void` | Deletes the existing project given by user |
| `DeleteAllProjects()` | `void` | Deletes all the projects |
| `DownladDocumentsFromServerWithOptions(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrVariantRule As String, vbReadOnly As Boolean, vbAllLevel As Boolean, dwDownloadOption As ULong, [pvarListOfFiles As SAFEARRAY(Variant)*])` | `void` | Checkout document from the server with options given by the user. |
| `GetListOfIndirectFilesForGivenFile(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrVariantRule As String, [out] pvarListOfIndirectFiles As Variant*)` | `void` | Returns all the indirect file names. |
| `GetMappedPropertiesForGivenFile(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, [out] pvarListOfProperties As Variant*)` | `void` | Return all the mapped properties from server for a given file |
| `GetListOfFilesFromInsightXTServer(bstrDirctFileItemId As String, bstrDirctFileItemRevId As String, [out] vFileNames As Variant*, [out] nFiles As Long*)` | `void` | Get list of files from server. |
| `GetTALLogFileName([out] bstrLogFileName As String*)` | `void` | Writes the given string into the Developer TALLog of InsightXT |
| `ValidateTcObjectModel(bstrFilename As String, bstrOldItemID As String, bstrOldRev As String, [out] bIsTcModelCorrect As Boolean*, [out] bsrtCompResult As String*, [vRevisionRule As Variant*], [vValidateBOMOnly As Variant*], [[out] nNoOfServerComponents As Long*])` | `void` | It verifies BOM created on server |
| `GetBomStructure(bstrItemId As String, bstrItemRevId As String, bstrRevisionRule As String, bDeepList As Boolean, [out] NoOfComponents As Long*, [out] ListOfItemRevIds As Variant*, [out] ListOfFileSpecs As Variant*)` | `void` | Returns the BOM Structure for the input ItemRev from the server |
| `GetItemRevBasedOnSEType(nSEType As TCESETypes, bstrUserName As String, [out] ListOfItemRevIds As Variant*)` | `void` | Returns a list of Item ID and Item Revision ID based on a SE Types |
| `GetItemTypesInfo([out] pbstrXML As String*, [out] pbstrDefaultItemType As String*)` | `void` | Returns item types in xml and default item type |
| `GetSmartCodes([in,out] pvarSmartCodesInfo As Variant*)` | `void` | Gets Smart Codes from server |
| `UnGetSmartCodes(ppsaUnGetInfo As SAFEARRAY(Variant)*)` | `void` | Resets Assigned Smart Codes on server |
| `CheckInDocumentsToInsightXTServerEx(pvarFilesToBeCheckedInInfo As Variant*, pvarArguments As Variant*)` | `void` | CheckIn the Documents to the Server |
| `IsItemTypeSmartCodesConfigured(bstrItemType As String, pvbIsSmartCodesConfigured As Boolean*)` | `void` | Tells given item type is Smart Codes configured or not |
| `GetInsightXTOrTCPreferenceValues([in,out] pvarPreferenceInfo As Variant*)` | `void` | Gets TC or InsightXT preference value |
| `UpdateStatusInformation(psaCacheFiles As SAFEARRAY(Variant)*)` | `void` | Updates status information for given files in the cache |
| `GetProjectsForLoggedInUSer([out] pvarListOfUserProjects As Variant*, [out] pvarListOfUserProjectUIDs As Variant*)` | `void` | Returns the projects for given user. |
| `GetProjectsForGivenItemIDs([in,out] pvarListOfItemIDsAndProjects As Variant*)` | `void` | Returns the projects for given ItemID. |
| `AddOrRemoveItemsToOrFromProjects(pvarItemInfoToAddOrRemoveToProjects As Variant*)` | `void` | Returns the projects for given ItemID. |
| `CheckBomStructure(bstrItemId As String, bstrItemRevId As String, bstrRevisionRule As String, [out] bIsDuplicateBOMLineExists As Boolean*, [out] ListOfDupliacteObjIDs As Variant*)` | `void` | Check for duplicate object IDs in the BOM Structure from the server for the input ItemRev |
| `GetItemContentTypesSupportingRevisioning([out] pvarListOfContentTypes As Variant*)` | `void` | Returns the list of Item Content Types which support revisioning. |
| `ProcessUpdateDrawing([out] bTerminateProcess As Boolean*)` | `void` | Perform Update Drawing Process |
| `SESPUpdateWFCallouts(plistItemAndRevId As Variant*, pListOldAndNewPropName As Variant*, [out] ListOfFailedDrafts As Variant*, [out] bTerminateProcess As Boolean*)` | `void` | Perform update callouts for SESP |
| `SESPGetActiveUrl([out] activeUrl As Variant*)` | `void` | Returns the active url set in server manager for SESP |
| `IsInsightXTLicenseAvailable([out] bIsInsightXTLicenseAvailable As Boolean*)` | `void` | Is Insight XT License Available |
| `PutContentTypeIntoStorage(bstrFilename As String, bstrItemType As String, bItemRevType As String, bContentType As String)` | `void` | Put Content Types as Custom property |
