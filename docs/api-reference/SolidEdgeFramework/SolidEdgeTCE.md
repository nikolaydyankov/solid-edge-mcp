<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SolidEdgeTCE

## SolidEdgeTCE

*dispinterface* · `{9214A28E-88FA-46E5-96D8-FA25882D6C6F}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetPDMCachePath([out] bStrCachePath As String*)` | `void` | Get Cache Path |
| `CheckInDocumentsToTeamCenterServer(ppsaFileList As SAFEARRAY(Variant)*, bOnlyUpload As Boolean)` | `void` | CheckIn the Documents to the Server |
| `CheckOutDocumentsFromTeamCenterServer(bstrDirctFileItemId As String, bstrDirctFileItemRevId As String, bOnlyDownload As Boolean, [bstrFilename As String], [enumDownloadLevel As DocumentDownloadLevel])` | `void` | Checkout the File from the server |
| `IsTeamCenterFileCheckedOut(bstrFilename As String)` | `Int` | Checks Whether File is Checked Out or not |
| `GetDocumentUID(bstrFilename As String, [out] bstrItemId As String*, [out] bstrItemRev As String*)` | `void` | Get the UID of the document |
| `DoesTeamCenterFileExists(bstrItemId As String, bstrItemRev As String, [out] bFileExists As Boolean*)` | `void` | Checkes whether the FileExists on the server |
| `GetTeamCenterMode([out] bIsTeamCenterMode As Boolean*)` | `void` | Returns TRUE/FALSE depending on whether the TeamCenter Mode Set or not |
| `SetTeamCenterMode(bMode As Boolean)` | `void` | Sets the TeamCenter Mode |
| `ValidateLogin(bstrUserName As String, bstrPassword As String, bstrGroup As String, bstrUserRole As String, bstrDBUrl As String)` | `void` | Validates the Login |
| `AssignItemID(bstrItemType As String, [out] bstrItemId As String*, [out] bstrItemRev As String*)` | `void` | Generate the Item ID and Item RevisionID |
| `PutItemTypeAsCustomProp(bstrFilename As String, bstrItemType As String)` | `void` | Put Item Type as Custom property |
| `GetDatasetNameFromCookie(bstrFilename As String, [out] bstrDatasetName As String*)` | `void` | Get the Dataset Name of the document |
| `DeleteFilesFromCache(psaCacheFiles As SAFEARRAY(Variant)*)` | `void` | Deletes files in the cache |
| `ImportDocumentsToServer(lnumberOfDocumentsFoldersToImport As Long, psalistOfFilesFoldersToImport As SAFEARRAY(Variant)*, bstrUserName As String, bstrPassword As String, bstrGroup As String, bstrUserRole As String, bstrDBUrl As String, bImportAsPrecise As Boolean, [bPerformOnlyDryRun As Boolean], [bDisplayAlert As Boolean], [bIsFromATP As Boolean], [bIsOverwrite As Boolean], [brestart As Boolean], [bLinkTraversal As Boolean], [bIncludeSubFolders As Boolean], [bstrFolderUID As String*])` | `void` | Import unmanaged files to the server |
| `OnUndoCheckOutDocuments(psaCacheFiles As SAFEARRAY(Variant)*)` | `void` | Undo checkout files in the cache |
| `OnSynchronizeFile(psaSynchFiles As SAFEARRAY(Variant)*, [enumSyncOption As SyncOption])` | `void` | Synchronize files from cache |
| `GetOutOfDateDocuments([out] pvarListOfOutOfDateDocuments As Variant*)` | `void` | Gives the list of outofdate documents |
| `GetUserLogMessages([out] pvarUserLogMessages As Variant*)` | `void` | Gives the list of userlog messages |
| `SaveAsToTeamCenter(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrFolderName As String, [out] pvarListOldAndNewItemIDRevsFileNames As Variant*)` | `void` | Save as the file under new item. |
| `ReviseToTeamCenter(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrFolderName As String, [out] pvarListOldAndNewItemIDRevsFileNames As Variant*)` | `void` | Create a new revision of a file |
| `OnGetWhereUsedForAutomation(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, [out] pvarListOfWhereUsedDocuments As Variant*)` | `void` | Gives the list of whereused documents |
| `CreateNewProject(bstrProjectName As String)` | `void` | Creates the new project under default cache location |
| `DeleteProject(bstrProjectName As String)` | `void` | Deletes the existing project given by user |
| `DeleteAllProjects()` | `void` | Deletes all the projects |
| `DownladDocumentsFromServerWithOptions(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrVariantRule As String, vbReadOnly As Boolean, vbAllLevel As Boolean, dwDownloadOption As ULong, [pvarListOfFiles As SAFEARRAY(Variant)*])` | `void` | Checkout document from the server with options given by the user. |
| `GetListOfIndirectFilesForGivenFile(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrVariantRule As String, [out] pvarListOfIndirectFiles As Variant*)` | `void` | Returns all the indirect file names. |
| `GetMappedPropertiesForGivenFile(bstrItemId As String, bstrItemRev As String, bstrDataSetFileName As String, [out] pvarListOfProperties As Variant*)` | `void` | Return all the mapped properties from server for a given file |
| `GetListOfFilesFromTeamcenterServer(bstrDirctFileItemId As String, bstrDirctFileItemRevId As String, [out] vFileNames As Variant*, [out] nFiles As Long*)` | `void` | Get list of files from server. |
| `GetTALLogFileName([out] bstrLogFileName As String*)` | `void` | Writes the given string into the Developer TALLog of SEEC |
| `ValidateTcObjectModel(bstrFilename As String, bstrOldItemID As String, bstrOldRev As String, [out] bIsTcModelCorrect As Boolean*, [out] bsrtCompResult As String*, [vRevisionRule As Variant*], [vValidateBOMOnly As Variant*], [[out] nNoOfServerComponents As Long*])` | `void` | It verifies BOM created on server |
| `GetBomStructure(bstrItemId As String, bstrItemRevId As String, bstrRevisionRule As String, bDeepList As Boolean, [out] NoOfComponents As Long*, [out] ListOfItemRevIds As Variant*, [out] ListOfFileSpecs As Variant*)` | `void` | Returns the BOM Structure for the input ItemRev from the server |
| `GetItemRevBasedOnSEType(nSEType As TCESETypes, bstrUserName As String, [out] ListOfItemRevIds As Variant*)` | `void` | Returns a list of Item ID and Item Revision ID based on a SE Types |
| `GetItemTypesInfo([out] pbstrXML As String*, [out] pbstrDefaultItemType As String*)` | `void` | Returns item types in xml and default item type |
| `GetSmartCodes([in,out] pvarSmartCodesInfo As Variant*)` | `void` | Gets Smart Codes from server |
| `UnGetSmartCodes(ppsaUnGetInfo As SAFEARRAY(Variant)*)` | `void` | Resets Assigned Smart Codes on server |
| `CheckInDocumentsToTeamCenterServerEx(pvarFilesToBeCheckedInInfo As Variant*, pvarArguments As Variant*)` | `void` | CheckIn the Documents to the Server |
| `IsItemTypeSmartCodesConfigured(bstrItemType As String, pvbIsSmartCodesConfigured As Boolean*)` | `void` | Tells given item type is Smart Codes configured or not |
| `GetSEECOrTCPreferenceValues([in,out] pvarPreferenceInfo As Variant*)` | `void` | Gets TC or SEEC preference value |
| `UpdateStatusInformation(psaCacheFiles As SAFEARRAY(Variant)*)` | `void` | Updates status information for given files in the cache |
| `GetProjectsForLoggedInUSer([out] pvarListOfUserProjects As Variant*, [out] pvarListOfUserProjectUIDs As Variant*)` | `void` | Returns the projects for given user. |
| `GetProjectsForGivenItemIDs([in,out] pvarListOfItemIDsAndProjects As Variant*)` | `void` | Returns the projects for given ItemID. |
| `AddOrRemoveItemsToOrFromProjects(pvarItemInfoToAddOrRemoveToProjects As Variant*)` | `void` | Returns the projects for given ItemID. |
| `CheckBomStructure(bstrItemId As String, bstrItemRevId As String, bstrRevisionRule As String, [out] bIsDuplicateBOMLineExists As Boolean*, [out] ListOfDupliacteObjIDs As Variant*)` | `void` | Check for duplicate object IDs in the BOM Structure from the server for the input ItemRev |
| `AutoAssign(vbAutoAssign As Boolean)` | `void` | Auto assign CPD values |
| `GetMFKAttributesForGivenItemType(bstrItemType As String, [out] pvMFKAttributes As Variant*)` | `void` | Get MFK attributes. |
| `SetPDMProperties(bstrOldFileName As String, pvarListOfPropsForFileSaveAs As Variant*, [out] bstrNewFileName As String*)` | `void` | Save as file to Teamcenter |
| `GetCurrentUserName([out] bStrCurrentUser As String*)` | `void` | Get current user name |
| `GetDocumentUIDEx(bstrFilename As String, [out] bstrItemId As String*, [out] bstrItemRev As String*, [out] bstrItemUID As String*, [out] bstrRevUID As String*)` | `void` | Get the ItemID, Rev, ItemUID and RevUID of the document |
| `DoesTeamCenterFileExistsUsingKeyProperties(bstrItemType As String, pvarMFKAttrInfo As Variant*, bstrItemRev As String, [out] bFileExists As Boolean*)` | `void` | Checkes whether the FileExists on the server. Extended for MFK |
| `CheckOutDocumentsFromTeamCenterServerUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrItemType As String, bstrDirctFileItemRevId As String, bOnlyDownload As Boolean, [bstrFilename As String], [enumDownloadLevel As DocumentDownloadLevel])` | `void` | Checkout the File from the server using MFKAttributes as input |
| `GetTeamcenterVersion([out] bstrMajorVersion As String*, [out] bstrCompleteVersion As String*)` | `void` | Get the current Teamcenter version information |
| `GetItemIDAndRevisionPatterns(bstrItemType As String, [out] pvarItemIDPattern As Variant*, [out] pvarRevisionPattern As Variant*)` | `void` | Gives ItemID and Revision pattern if any for the given ItemType |
| `AssignItemIDAndRevUsingPatterns(bstrItemType As String, bstrItemIDPattern As String, bstrRevisionPattern As String, [out] pItemIDPattern As String*, [out] pRevisionPattern As String*)` | `void` | Gives ItemID and Revision according to the pattern given as input to this API |
| `GetItemTypesInfoEx(bstrFilename As String, [out] pvarItemTypeList As Variant*)` | `void` | Get information of ItemType for a particular Dataset Type |
| `MapMFKAttributtesToFileProperties(bstrFilename As String, psaMFKAttributes As SAFEARRAY(Variant)*, [out] pvarPropertyInfo As Variant*)` | `void` | Get detailed information of properties of the given file |
| `GetListOfFilesFromTeamcenterServerUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrDirctFileItemRevId As String, bstrItemType As String, [out] vFileNames As Variant*, [out] nFiles As Long*)` | `void` | Get list of files from server using Key Properties. |
| `GetBomStructureUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrItemRevId As String, bstrItemType As String, bstrRevisionRule As String, bDeepList As Boolean, [out] NoOfComponents As Long*, [out] ListOfItemRevIds As Variant*, [out] ListOfFileSpecs As Variant*)` | `void` | Returns the BOM Structure for the input ItemRev from the server using Key Propeties |
| `CheckBomStructureUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrItemRevId As String, bstrItemType As String, bstrRevisionRule As String, [out] bIsDuplicateBOMLineExists As Boolean*, [out] ListOfDupliacteObjIDs As Variant*)` | `void` | Check for duplicate object IDs in the BOM Structure from the server for the input ItemRev and using Key Properties |
| `SaveAsToTeamCenterUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrItemType As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrFolderName As String, [out] pvarListOldAndNewItemIDRevsFileNames As Variant*)` | `void` | Save as the file under new item using Key Properties. |
| `ReviseToTeamCenterUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrItemType As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrFolderName As String, [out] pvarListOldAndNewItemIDRevsFileNames As Variant*)` | `void` | Create a new revision of a file using Key Properties. |
| `GetListOfIndirectFilesForGivenFileUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrItemType As String, bstrDataSetFileName As String, bstrRevisionRule As String, [out] pvarListOfIndirectFiles As Variant*)` | `void` | Returns all the indirect file names using Key Properties. |
| `GetMappedPropertiesForGivenFileUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrItemType As String, bstrDataSetFileName As String, [out] pvarListOfProperties As Variant*)` | `void` | Return all the mapped properties from server for a given file using Key Properties |
| `ValidateTcObjectModelUsingKeyProperties(bstrFilename As String, pvarMFKAttrInfo As Variant*, bstrItemType As String, bstrOldRev As String, [out] bIsTcModelCorrect As Boolean*, [out] bsrtCompResult As String*, [vRevisionRule As Variant*], [vValidateBOMOnly As Variant*], [[out] nNoOfServerComponents As Long*])` | `void` | It verifies BOM created on server using Key Properties |
| `OnGetWhereUsedForAutomationUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrItemType As String, bstrDataSetFileName As String, [out] pvarListOfWhereUsedDocuments As Variant*)` | `void` | Gives the list of whereused documents using Key Properties |
| `DownloadDocumentsFromServerWithOptionsUsingKeyProperties(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrItemType As String, vbReadOnly As Boolean, vbAllLevel As Boolean, dwDownloadOption As ULong, [pvarListOfFiles As SAFEARRAY(Variant)*])` | `void` | Checkout document from the server with options given by the user and also using Key Properties provided by user. |
| `ValidateKeyProperties(pvarMFKAttrInfo As Variant*, bstrRevID As String, bstrItemType As String, [out] pvarListOfPropsVsStatus As Variant*)` | `void` | Validate the key properties given by user and inform if they are valid or not. |
| `GetStorageNameForProperties(bstrFilename As String, [out] pvarListOfPropInfo As Variant*)` | `void` | Get detail information of particular properties. |
| `GetErrorMessages([out] pvarListOfErrorMsgs As Variant*, [out] pvarListOfWarningMsgs As Variant*, [out] pvarListOfInformationalMsgs As Variant*)` | `void` | Gives the list of Errors/Warnings/Informational messages logged during perticular operation |
| `GetAllRevisions(pvarMFKAttributes As Variant*, bstrItemType As String, [out] pvarRevisionList As Variant*)` | `void` | Gives all the revisions and their RevUIDs under a Item |
| `CreateZipOfCache(bstrSourceCachePath As String, bstrDestinationZipPath As String)` | `void` | Creates a zip of the given cache location at the given destination |
| `GetListOfWorkflows(pvarMFKAttributes As Variant*, bstrItemType As String, bstrItemRev As String, bGetFiltered As Boolean, [out] pVarWorkflows As Variant*)` | `void` | It gives list of all workflows present in Teamcenter. |
| `ExecuteWorkflow(pvarMFKAttributes As Variant*, bstrItemType As String, bstrItemRev As String, bstrprocessName As String, bstrProcessDesr As String, bstrTemplate As String, [out] pVarOut As Variant*)` | `void` | It Execute workflow on item revision. |
| `GetActivePDMMode([out] activePDM As ULong*)` | `void` | It gives the currently active PDM mode. |
| `GetSolidEdgePreferencePath([out] lpSEPreferencePath As String*)` | `void` | It gives solid edge preference path. |
| `SetSEECOptions(enumSEECDialog As SEECOptions, dwValue As ULong*)` | `void` | It allows user to set options on SEEC dialogs. |
| `GetBOMProperties(pvarMFKAttributes As Variant*, bstrItemRevId As String, bstrItemType As String, bstrRevisionRule As String, [out] NoOfComponents As Long*, [out] FileOccProp As Variant*)` | `void` | Returns the BOM Structure properties for the input ItemRev from the server |
| `PublishFamilyOfAssemblyMembers(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrItemType As String, psaMemberInfo As SAFEARRAY(Variant)*, [out] pvarListOfWhereUsedDocuments As Variant*)` | `void` | Publish Family Of Assembly members and parents |
| `GetFamilyOfAssemblyMembers(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrItemType As String, [out] psaPublishedMemberInfo As Variant*, [out] psaUnpublishedMemberInfo As Variant*)` | `void` | Get Published and unpublished Family Of Assembly members |
| `GetWhereUsedInfoForPublishedFamilyOfAssembly(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrItemType As String, [out] pvarListOfWhereUsedDocuments As Variant*)` | `void` | Get whereused info for Published Family Of Assembly |
| `GetWhereUsedInfo(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrItemType As String, bstrDataSetFileName As String, [out] pvarListFilesWithMFKAttributes As Variant*)` | `void` | Gives the list of whereused documents info |
| `PublishMembersOfActiveFamilyOfAssemblyDocument(psaMemberInfo As SAFEARRAY(Variant)*, [out] pvarListOfWhereUsedDocuments As Variant*)` | `void` | Publish Active documents Family Of Assembly members and parents |
| `GetWhereUsedInfoForPublishedActiveFamilyOfAssemblyDocument([out] pvarListOfWhereUsedDocuments As Variant*)` | `void` | Get whereused info for Active document Published Family Of Assembly |
| `GetFamilyOfAssemblyMembersOfActiveDocument([out] psaPublishedMemberInfo As Variant*, [out] psaUnpublishedMemberInfo As Variant*)` | `void` | Get Published and unpublished Family Of Assembly members of active document |
| `GetTeamcenterDefaultItemTypePreference(bstrFilename As String, [out] bstrDefaultItemType As String*)` | `void` | Gets value of TC preference SEEC_Default_ItemType for given filename |
| `CreateBOMAndRelations(pvarContainerInfo As Variant*, psaComponentsInfo As SAFEARRAY(Variant)*, bUploadFile As Boolean, bCreatePreciseBOM As Boolean, bstrRevRule As String, [out] bHasOverrideBody As Boolean*)` | `void` | Creates the  BOM and GRM relations on server |
| `UploadModelViewsOfActiveAssemblyDocument()` | `void` | Upload Model views of active assembly document |
| `ExtractTranslatedFiles(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrRevisionRule As String, bstrItemType As String, bstrEtractLocation As String, bstrDataSetFileName As String, dwExpandSelectionOptions As ULong, pvarSEFiletypeFilters As Variant*, pvarRelationFilters As Variant*, pvarReferanceFilters As Variant*, pvarExportFileextensions As Variant*, [out] pvarListOfFiles As Variant*)` | `void` | Extract Translated files from Teamcenter |
| `ExtractTranslatedFilesOfActiveDocument(bstrEtractLocation As String, dwExpandSelectionOptions As ULong, pvarSEFiletypeFilters As Variant*, pvarRelationFilters As Variant*, pvarReferanceFilters As Variant*, pvarExportFileextensions As Variant*, [out] pvarListOfFiles As Variant*)` | `void` | Extract Translated files of Active document from Teamcenter |
| `CloneDraftDocument(vbOpenCloneDocument As Boolean)` | `void` | Clone active draft document and save to the same item rivision |
| `GetMFKAttributesAndItemTypeForGivenFile(bstrFilename As String, [out] bstrItemType As String*, [out] pvarMFKAttributeValues As Variant*)` | `void` | Get MFK attributes and ItemType for given file |
| `SetPDMPropsAndUploadTranslatedFile(bstrOldFileName As String, pvarListOfPropsForFileSaveAs As Variant*, [in,out] bstrNewFileName As String*)` | `void` | Set PDM properties and Upload translated files to Teamcenter |
| `GetListOfFilesUnderItemRevision(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrItemType As String, [out] pvarSEFileListUnderItemRev As Variant*, [out] pvarAllFileListUnderItemRev As Variant*)` | `void` | Gives the list of files present under given item revision using Key Properties |
| `GetTCSaveAsTranslationMBDPrefValues([out] bRelation As String*, [out] bDatasetType As String*, [out] bNamedReference As String*, [out] bStringToAppend As String*, [out] bIncludeRevName As Boolean*)` | `void` | Get SaveAs_Translation Teamcenter preferance values |
| `GetRequiredPDMProperties(bstrFilename As String, pvarProperties As Variant*, [out] pvarPropertiesWithValues As Variant*)` | `void` | Get required Solid Edge PDM property values |
| `GetActiveDocumentFilename([out] bstrFilename As String*, [out] bstrDisplayname As String*, [out] bstrReservedname As String*)` | `void` | Get active Documrnts filename |
| `GetTeamcenterInformation(bstrFilename As String, [out] psaTCInfo As Variant*)` | `void` | Get Teamcenter Information |
| `OnUndoCheckOutDocumentsEx(psaCacheFiles As SAFEARRAY(Variant)*, bIgnoreFileModifiedStatus As Boolean)` | `void` | Undo checkout files in the cache.Extended for modified files |
| `GetTCSaveAsTranslationPrefValues(bstrExportType As String, [out] bRelation As String*, [out] bDatasetType As String*, [out] bNamedReference As String*, [out] bStringToAppend As String*, [out] bIncludeRevName As Boolean*)` | `void` | Get Save_Translation_Teamcenter preferance values |
| `DownloadDocumentsFromServerWithOptionsUsingKeyPropertiesEx(pvarMFKAttrInfo As Variant*, bstrItemRev As String, bstrDataSetFileName As String, bstrRevisionRule As String, bstrVariantRule As String, bstrItemType As String, vbReadOnly As Boolean, vbAllLevel As Boolean, dwDownloadOption As ULong, [pvarListOfFiles As SAFEARRAY(Variant)*])` | `void` | Checkout document from the server with options given by the user and also using Key Properties provided by user. |
| `ValidateLogin_TCCS(bstrUserName As String, bstrPassword As String, bstrGroup As String, bstrUserRole As String, bstrDBUrl As String, bstrDBDesc As String)` | `void` | Validates the TCCS Login |
| `GetTCSaveAsTranslationPrefValuesEx(bstrExportType As String, [out] bRelation As String*, [out] bDatasetType As String*, [out] bNamedReference As String*, [out] bStringToAppend As String*, [out] bAutomaticVsManualTranslation As String*, [out] bIncludeRevName As Boolean*)` | `void` | Get Save_Translation_Teamcenter preferance values Options |
| `CheckInStdPartsToTeamcenter(ppsaFileList As SAFEARRAY(Variant)*, bOnlyUpload As Boolean)` *(hidden)* | `void` | CheckIn the Standard Parts to the Teamcenter Server |
| `VerifyFileExistenceOnTC(pvarMFKAttrInfo As Variant*, bstrItemType As String, bstrItemRev As String, bstrSEFileName As String, bstrDSType As String, bstrExtnOfTranslatedFile As String, bstrDSRelationType As String, bstrNRRelationType As String, [out] bExistingFileName As String*)` *(hidden)* | `void` | Verify the existence of file based on Dataset type |
