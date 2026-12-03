<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Application

## Application

*dispinterface* · `{DED89DB0-45B6-11CE-B307-0800363A1E02}`

Provides the properties and methods necessary for a Visual Basic user to drive Solid Edge programmatically.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ActiveDocument` | `Object` | read-only | Returns the currently active document. |
| `ActiveEnvironment` | `String` | read-only | Returns the environment that belongs to the current active window of the document. |
| `ActivePrinter` | `String` | read-only | Returns the name of the active printer. |
| `ActiveSelectSet` | [SelectSet*](SelectSet.md) | read-only | Returns the SelectSet object for the currently active window. |
| `ActiveStatusBarPart` | `Int` | read/write | Sets and returns the current active status bar part. |
| `ActiveWindow` | `Object` | read-only | Returns the active Window object. |
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Caption` | `String` | read/write | Sets and returns the caption of the referenced object. |
| `DefaultFilePath` | `String` | read/write | Sets and returns the default path used when files are opened. |
| `DelayCompute` | `Boolean` | read/write | Specifies whether or not to suspend the computing process. |
| `DisplayAlerts` | `Boolean` | read/write | Enables or disables the display of alerts and messages. |
| `DisplayFullScreen` | `Boolean` | read/write | Specifies whether or not the referenced Application object is maximized. |
| `DisplayRecentFiles` | `Boolean` | read/write | Specifies whether or not the used file list is appended to the File menu of the referenced Application object. |
| `DisplayRecentFilesCount` | `Long` | read/write | Sets and returns the number of files that are displayed in the most recently used (MRU) list. |
| `Documents` | [Documents*](Documents.md) | read-only | Returns the collection of documents that are owned by the referenced Application object. |
| `Environments` | [Environments*](Environments.md) | read-only | Returns a collection of Environment objects that are owned by the referenced Application object. |
| `Height` | `Int` | read/write | Returns the height of the referenced object. |
| `hWnd` | `Long` | read-only | Returns the window handle for the referenced object. |
| `Interactive` | `Boolean` | read/write | Specifies whether or not the referenced Application object can be used interactively. |
| `Left` | `Int` | read/write | Specifies the distance (in twips) between the internal left edge of an object and the left edge of its container. |
| `MailSession` | `Long` | read-only | Returns the MAPI mail session number. |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | [Application*](Application.md) | read-only | Returns the parent object for the referenced object. |
| `ScreenUpdating` | `Boolean` | read/write | Determines if the screen updating is enabled or disabled. |
| `StatusBar` | `String` | read/write | Sets and returns the caption text that is displayed in the referenced Application object. |
| `StatusBarDelayUpdate` | `Boolean` | read/write | Specifies whether to immediately update the status bar or to defer the update to the idle loop. |
| `StatusBarHeight` | `Int` | read-only | Returns the height of the status bar. |
| `StatusBarPartCount` | `Int` | read/write | Sets and returns the number of parts or sections into which the status bar is divided. |
| `StatusBarPartWidth` | `Int` | read/write | Returns the width of the current active part of the status bar. |
| `StatusBarVisible` | `Boolean` | read/write | Specifies whether or not the status bar is visible. |
| `Top` | `Int` | read/write | Sets and returns the distance from the top of the screen to the top of the referenced object or control. |
| `UsableHeight` | `Int` | read-only | Returns the height of the usable vertical space in the application window. |
| `UsableWidth` | `Int` | read-only | Returns the width of the usable horizontal space in the application window area. |
| `UserName` | `String` | read/write | Returns the name of the current user. |
| `Value` | `String` | read-only | Returns the name of the application, the value of a dimension, the value of a custom property, or the value of a variable. |
| `Version` | `String` | read-only | Returns the version number of the referenced Application object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Width` | `Int` | read/write | Returns the width of the referenced object. |
| `Windows` | [Windows*](Windows.md) | read-only | Returns a collection of Window objects. |
| `WindowState` | `Int` | read/write | Returns or sets the state of the referenced window. |
| `ApplicationEvents` | [ApplicationEvents*](ApplicationEvents.md) | read-only | Returns the ApplicationEvents object for the referenced Application object. |
| `ApplicationWindowEvents` | [ApplicationWindowEvents*](ApplicationWindowEvents.md) | read-only | Returns the ApplicationWindowEvents object for the referenced Application object. |
| `ActiveDocumentType` | [DocumentTypeConstants](enums.md#documenttypeconstants) | read-only | Returns the type of the currently active document. |
| `FileUIEvents` | [FileUIEvents*](FileUIEvents.md) | read-only | Returns the FileUIEvents object for the referenced Application object. |
| `BeforeFileSaveAsEvents` | [BeforeFileSaveAsEvents*](BeforeFileSaveAsEvents.md) | read-only | Returns the BeforeFileSaveAsEvents object for the referenced Application object. |
| `AddIns` | [AddIns*](AddIns.md) | read-only | Returns the AddIns object for the referenced Application object. |
| `EnableStereo` | `Boolean` | read/write | Specifies whether or not the referenced Application object will support the creation of stereoscopic displays. |
| `EdgeBarVisible` | `Boolean` | read/write | Specifies whether or not the Edge Bar is visible for the referenced Application object. |
| `FeatureLibraryEvents` | [FeatureLibraryEvents*](FeatureLibraryEvents.md) | read-only | Returns the FeatureLibraryEvents object for the referenced Application object. |
| `ActiveObject(Type As SeObjectType)` | `Object` | read-only | Returns an Object from the active document. The type of object returned is specified by Type. |
| `Insight` | [Insight*](Insight.md) | read-only |  |
| `ApplicationV8AfterDocumentOpenEvent` | [ApplicationV8DocumentOpenEvent*](ApplicationV8DocumentOpenEvent.md) | read-only | Returns the ApplicationV8DocumentOpenEvent object for the referenced Application object. |
| `FeatureSelectedFromPFEvents` | [FeatureSelectedFromPFEvents*](FeatureSelectedFromPFEvents.md) | read-only | Returns an Object of feature selected from path finder |
| `SaveAllSelection` | [eSaveAllOption](enums.md#esavealloption) | read/write | Gets or sets save all selection option |
| `NewFileUIEvents` | [NewFileUIEvents*](NewFileUIEvents.md) | read-only | Returns the NewFileUIEvents object for the referenced Application object. |
| `ShortcutMenuEvents` | [ShortcutMenuEvents*](ShortcutMenuEvents.md) | read-only | Returns the ShortcutMenuEvents object for the referenced Application object. |
| `ApprenticeMode` | `Boolean` | read/write |  |
| `ShowStartupScreen` | `Boolean` | read/write |  |
| `SolidEdgeTCE` | [SolidEdgeTCE*](SolidEdgeTCE.md) | read-only |  |
| `SolidEdgeInsightXT` | [SolidEdgeInsightXT*](SolidEdgeInsightXT.md) | read-only |  |
| `IsIdling(MilliSec As Long)` | `Boolean` | read-only |  |
| `ResolveLink` *(hidden)* | `Boolean` | read/write |  |
| `ProcessID` | `Int` | read-only | Returns the processID of the application. |
| `SEECEvents` | [SEECEvents*](SEECEvents.md) | read-only |  |
| `SESPEvents` | [SESPEvents*](SESPEvents.md) | read-only |  |
| `BiDMEvents` | [BiDMEvents*](BiDMEvents.md) | read-only |  |
| `Customization` | [Customization*](Customization.md) | read-only | An object that is used to customize the user interface. |
| `RegistryPath` | `String` | read-only | Returns the path to the HKEY_CURRENT_USER registry hive for Solid Edge. |
| `AppDataFolder` | `String` | read-only | Returns the path to the user's AppData folder for Solid Edge. |
| `CommandPredictionLearningMode` | `Boolean` | read/write | Returns whether the user wants learning mode on. |
| `SoldToID` | `String` | read-only | Returns SoldToID of the Application. |
| `LicenseType` | `String` | read-only | Returns License type of the Application. |
| `ActiveFramehWnd` | `Long` | read-only | Returns the window handle for the referenced object. |
| `DynamicVisualization` | [DynamicVisualization*](DynamicVisualization.md) | read-only |  |
| `LicenseHandle` | `LongLong` | read-only |  |
| `OpenNonSolidEdgeFileUIEvents` | [OpenNonSolidEdgeFileUIEvents*](OpenNonSolidEdgeFileUIEvents.md) | read-only | Returns the OpenNonSolidEdgeFileEvents object for the referenced Application object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Activate()` | `void` | Makes the referenced object the active one. |
| `GetOpenFileName([out] LinksUpdate As LinksUpdateOption*, [out] AltLinkPath As String*, [out] DocAccess As DocumentAccess*, [out] OptNotify As NotifyOption*, [out] DocRelationAutoServer As Object*, [FileFilter As Variant], [FilterIndex As Variant], [Title As Variant], [IgnoreWarnings As Variant])` | `Variant` | Displays the File Open dialog box. |
| `SearchDocuments(bUseSearchScope As Boolean, bstrFolders As String, bIncludeSubFolders As Boolean, [out] ListOfFoundDocuments As Variant*, [out] iNumDocsFound As Long*, [varFileFilterOrText As Variant], [PropertyList As Variant], [ConditionList As Variant], [PropertyValueList As Variant], [varNumProps As Variant], [varCheckModified As Variant], [varNumberOfDays As Variant], [[out] ListOfTitles As Variant*], [[out] ListOfSubjects As Variant*], [[out] ListOfModifiedDates As Variant*])` | `Long` | Searched documents at specified managed/unmanaged location based of defined criteria |
| `GetSaveAsFileName([out] LinkSaveOption As Int*, [out] SelectedFilter As Long*, [InitialFilename As Variant], [FileFilter As Variant], [FilterIndex As Variant], [Title As Variant], [IsTemplate As Variant])` | `Variant` | Returns the new name of the file to save. |
| `FindFile()` | `Variant` | Displays the Find File dialog box. |
| `GetDirectoryName()` | `Variant` | Displays a directory browser dialog box and returns the selected directory name. |
| `MailLogoff()` | `void` | Closes an established MAPI mail session. |
| `MailLogon([Name As Variant], [Password As Variant], [DownloadNewMail As Variant])` | `void` | Logs into MAPI mail and establishes a mail session. |
| `Quit()` | `void` | Exits the referenced application. |
| `StartCommand(CommandID As SolidEdgeCommandConstants)` | `void` | Activates a specified Solid Edge command. |
| `CommandEnabled(CommandID As Int, strEnvironment As String, [out] bLicensed As Boolean*, [out] bUnknownCmd As Boolean*)` | `Boolean` |  |
| `CreateCommand(CmdFlags As Long)` | [Command*](Command.md) | Creates a Solid Edge command control. |
| `ReplaceReference([FromReference As Variant], [ToReference As Variant], [Scope As Variant], [Recursive As Variant])` | `void` | Determines the documents with a specified referenced in user-defined directories and replaces those references with the new reference. |
| `RunMacro(Filename As String)` | `void` | Executes a specified macro. |
| `GetGlobalParameter(Parameter As ApplicationGlobalConstants, [in,out] Value As Variant*)` | `void` | Returns the setting of a specified global parameter for the referenced Application or document object. |
| `SetGlobalParameter(Parameter As ApplicationGlobalConstants, Value As Variant)` | `void` | Sets the value of a specified global parameter for the referenced Application or document object. |
| `SetOLERequestPendingTimeout([SetOLERequestPendingTimeout As Variant])` | `void` | Determines in milliseconds the amount of time after an automation or OLE request is made before a busy message is displayed. The default value is 8000 milliseconds (8 seconds) |
| `SetOLEServerBusyTimeout([SetOLEServerBusyTimeout As Variant])` | `void` | Determines in milliseconds how long Solid Edge will go on retrying your automation or OLE requests before displaying the Component Busy dialog. The default value is 10000 milliseconds (10 seconds). |
| `CreateSEDocumentFromTDMAuto(bstrHostName As String, bstrServerName As String, bstrFolderLocation As String, bstrProject As String, bstrLibrary As String, bstrItemGUID As String, bstrVersionGUID As String, bstrVersionNumber As String, SEDocType As DocumentTypeConstants, bstrAssemblyTemplate As String, bstrPartTemplate As String)` *(hidden)* | `void` | CreateSEDocumentFromTDMAuto |
| `CreateSEDraftDocFromDXFAuto(bstrDxfFileName As String, bstrDraftFileLocation As String, bstrDraftTemplateFile As String, bstrclsidDoc As String)` *(hidden)* | `void` | CreateSEDraftDocFromDXFAuto |
| `CreateSEDocumentFromForeignFile(bstrForeignFilePath As String, bstrSEFileLocation As String, bstrTemplatePath As String, bstrClsid As String, MigrationType As BulkMigrationTypeConstants)` *(hidden)* | `void` | CreateSEDocumentFromForeignFile |
| `GetTemplateFileName([out] DocType As DocumentTypeConstants*, [FileFilter As Variant])` | `String` |  |
| `GetDefaultTemplatePath(DocType As DocumentTypeConstants)` | `String` |  |
| `SetDefaultTemplatePath(DocType As DocumentTypeConstants, TemplatePath As String)` | `void` |  |
| `DoIdle()` | `void` |  |
| `GetMaterialTable()` | [MatTable*](MatTable.md) |  |
| `SEAdminUpdate()` | `void` |  |
| `DisableEventsForGivenAddIn(bstrClsid As String)` | `void` | Disable firing the events for this AddIn. |
| `SetAddInInterfaces(bstrClsid As String, pSaUnknownPtrs As SAFEARRAY(IUnknown)*)` | `void` | Preapre the map of AddIns and their corresponding interfaces |
| `EnableEventsForGivenAddIn(bstrClsid As String)` | `void` | Enable firing the events for this AddIn. |
| `ShowCommand(nCmdID As Int, Highlight As Boolean)` | `void` |  |
| `WriteDocumentFormulaIntoXML(outputXMLPath As String, knownResXMLPath As String, [bDeepTree As Boolean])` | `void` |  |
| `SetBuiltInATPRunningFlagAndATPID(bRunningFlag As Boolean, strATPID As String)` | `void` |  |
| `SetValuesForBIDMCPD(pvarListOfValues As Variant*)` | `void` |  |
| `SetMessageForBIDMCPD(pvarListOfMessages As Variant*)` | `void` |  |
| `SetBIDMATPInfo(bstrATPClassName As String, bstrATPName As String, ATPId As Long)` | `void` |  |
| `GetCountOfOpenModelsInFemap()` | `Int` | Get count of models currently open in FEMAP |
| `GetDraftPrintUtility()` | `Object` | An object that is used to print Draft files. |
| `ArrangeWindows(Style As ArrangeWindowsStyles)` | `void` | Arranges windows |
| `GetOpenFileNameWithOptions(dwFlagForOpen As ULong, [out] LinksUpdate As LinksUpdateOption*, [out] AltLinkPath As String*, [out] DocAccess As DocumentAccess*, [out] OptNotify As NotifyOption*, [out] DocRelationAutoServer As Object*, [FileFilter As Variant], [FilterIndex As Variant], [Title As Variant], [IgnoreWarnings As Variant])` | `Variant` | Displays the File Open dialog box. |
| `SEGetFileVersionInfo(Filename As String, [out] DocType As DocumentTypeConstants*, [out] CreatedVersion As String*, [out] LastSavedVersion As String*, [out] GeometricVersion As ULong*)` | `void` | Returns the last saved and created version information of the file. |
| `GenerateMasterImportListForDataPrep(psalistOfFilesFolders As SAFEARRAY(Variant)*, IncludeSubFolders As Boolean, FileTypes As ULong, TimeStamp As String, WorkingFolderLocation As String, [out] OrderedCSVFilePath As String*, [out] UnOrderedCSVFilePath As String*, [out] BrokenLinkXMLFilePath As String*, [out] iNumberOfBrokenLinks As Int*, [out] LinkReportFilePath As String*, [out] ErrorMsg As String*, [out] ErrCode As GenerateMasterImportListError*)` *(hidden)* | `void` | Generate Master import list for data preparation |
| `FindWhereUsedDocuments(DocumentPathName As Variant, psalistOfDirectories As SAFEARRAY(Variant)*, IncludeSubFolders As Boolean, psaFilterList As SAFEARRAY(Variant)*)` | `Variant` | Find WU for given files |
| `QuerySystemInformation(Search As String)` | `Variant` | Query System Information |
| `DisableBuilInDataMgmt(bDisableBuiltInDM As Boolean)` | `void` | Disable BuiltIn Data Mgmt |
| `GetRevisionLinkInfo(bstrFilePath As String, [out] pVarRevisionRoot As Variant*, [out] pVarRevisedFrom As Variant*)` | `void` | Returns revision link information from file storage |
| `GetRevisionsHistory(PathName As String, psaScope As SAFEARRAY(Variant)*, [out] psaRevHistoryFileNameList As Variant*, [out] psaRevHistoryRevisionFromList As Variant*)` | `void` | Returns the Revisions History for a Solid Edge file. |
| `OpenDraft()` | `void` | Opens where-referenced draft documents for selected 3d documents. |
| `GetLatestRevision(PathName As String, psaScope As SAFEARRAY(Variant)*, [out] bLatestRevPath As String*, [out] bLatestReleasedRevPath As String*)` | `void` | Returns the latest revision far a given File. |
| `GetTopLevelAssemblyFileNames(FileNames As SAFEARRAY(String)*, [out] TopLevelAssemblyFileNames As SAFEARRAY(String)*)` | `void` |  |
| `FindSEDocumentsContainingText(text_to_search As String, psaScope As SAFEARRAY(Variant)*, file_types As String, bIncludeSubFolders As Boolean, [out] FilesFoundInSearch As SAFEARRAY(String)*)` | `void` | Returns the list of Solid Edge files that contain given text. |
| `ResetConfigFile(eResetType As ConfigResetType, eConfigFileType As ConfigForForeignFileType, eTranslationMode As FileTranslationMode, [GroupName As String], [pFile As Variant*], [pTemplateName As Variant*])` | `void` |  |
| `GetNextDocumentNumbers(countOfFiles As Int, [out] pVarPrefix As Variant*, [out] pVarDocNumbs As Variant*)` | `Long` | Returns the next Document Numbers generated from NumberGenerator.dat file. |
| `Get_Set_UseBiDM_SEOption(bGet As Boolean, [out] iValue As Boolean*)` | `void` | Get or set 'Use Solid Edge Data Management' SE Option. True value means BiDM is ON, False is for ON. |
| `Get_Set_FileNamingRule(bGet As Boolean, [out] bValue As Boolean*)` | `void` | Get or set 'File Naming Rule' SE Option checkbox. True value means 'Use Document Number and Revision' rule set, False is for 'None'. |
| `GetDocNameFormulaForFile(bFilename As String)` | `String` | Returns the Document name formula for the given file. |
| `BiDM_RegisterCustomProps(bProcessCustomPropsFromPropSeed As Boolean, bProcessCustomPropsFromTemplates As Boolean)` | `void` | Register BiDM custom properties either from Propseed.txt or from Template file or from both |
| `PerformSolidEdgeWorkflow(bstrFilePath As String, [in,out] pSEWorkflowInfo As SolidEdgeWorkflowInfo*)` | `void` | Performs workflow |
| `GetSolidEdgeWorkflowInformation(bstrFilePath As String, [out] pSEWorkflowQueryInfo As SolidEdgeWorkflowQueryInfo*)` | `void` | Gets Solid Edge workflow details for a file |
| `SuspendMRU()` | `void` | Suspends adding files to the MRU duing the current session. |
| `ResumeMRU()` | `void` | Resumes adding files to the MRU during the current session. |
| `ClearMRU()` | `void` | Clears the MRU files |
| `AbortCommand(AbortAllCommands As Boolean)` | `void` | Aborts the active command. |
| `Publish3DPDF(bstrInputFileOrFolderPath As String, bstr3DPDFTemplateFile As String, [bIncludeSubFolders As Boolean], [bstrOutputFolderPath As String], [bstr3DPDFFileName As String], [bOpenPDFAfterPublish As Boolean], [bPublishHTML As Boolean], [bAddNextPrevButtons As Boolean], [bAddFileCustomPropsToPDF As Boolean], [bSelectAllPMIModelViewsForPDF As Boolean], [bstrDefaultModelView As String], [bGenAndAttachSTEPAP242 As Boolean], [bGenAndAttachJT As Boolean], [ListOfAttachments As Variant])` | `Boolean` | Publishes 3D PDF file(s) out of model files. |
| `ConvertByFilePath(InputFileOrFolderPath As String, OutputFileOrFolderPath As String)` *(hidden)* | `Boolean` | Converts all the files with given ext. from given folder/path to specific given file type at given folder/ath. |
| `GetListOfTopLevelAssembliesFromFolder(FolderPath As String, [out] TopAssembliesList As SAFEARRAY(String)*)` | `void` | Returns list of top assemblies from a given folder |
| `GenerateSourceImportListForDataPrep(psalistOfFilesFolders As SAFEARRAY(Variant)*, IncludeSubFolders As Boolean, FileTypes As ULong, TimeStamp As String, WorkingFolderLocation As String, [out] OrderedCSVFilePath As String*, [out] UnOrderedCSVFilePath As String*, [out] BrokenLinkXMLFilePath As String*, [out] iNumberOfBrokenLinks As Int*, [out] LinkReportFilePath As String*, [out] ErrorMsg As String*, [out] ErrCode As GenerateSourceImportListError*)` | `void` | Generate Source import list for data preparation |
| `OpenNoteLibrary()` | `void` | Opens the Note Library Document |
| `CloseNoteLibrary()` | `void` | Closes the Note Library Document |
| `GetSavedNoteList([out] saSavedNote As SAFEARRAY(String)*)` | `void` | Retrieves the list of Notes from the Note Library |
| `GetSavedNote(bstrNoteName As String)` | `IUnknown` | Retrieves the textbox object from the specified Note |
| `AddNote(bstrNoteName As String, bstrText As String, bNoteOverWrite As Boolean)` | `void` | Adds Note object to the Note Library |
| `Publish3DPDFEx(bstrInputFileOrFolderPath As String, bstr3DPDFTemplateFile As String, [bIncludeSubFolders As Boolean], [bstrOutputFolderPath As String], [bstr3DPDFFileName As String], [bOpenPDFAfterPublish As Boolean], [bPublishHTML As Boolean], [bAddNextPrevButtons As Boolean], [bAddFileCustomPropsToPDF As Boolean], [bSelectAllPMIModelViewsForPDF As Boolean], [bstrDefaultModelView As String], [bGenAndAttachSTEPAP242 As Boolean], [bGenAndAttachJT As Boolean], [ListOfAttachments As Variant], [bSelectAllNamedViewsForPDF As Boolean], [ListOfNamedViews As Variant], [ListOfPMIModelViews As Variant])` | `Boolean` | Publishes 3D PDF file(s) out of model files with selected PMI Model Views and Named Views |
| `GetActiveCommand()` | `Long` | Return command id of currently active command |
| `LicenseCheck(Type As SELicenseCheck, Feature As String)` | `Boolean` | License Check |
| `CreateSecurityString()` *(hidden)* | `String` |  |
| `GetRuntimeDebugValue(Name As String)` *(hidden)* | `Variant` | Get runtime debug registry value |
| `SetRuntimeDebugValue(Name As String, Value As Variant)` *(hidden)* | `void` | Set runtime debug registry value |
| `ExtractDataForAIAutomaticDrawingCreation(dftFileName As String, csvFilePath As String)` *(hidden)* | `void` |  |
| `CreateONNXModelsForAIAutomaticDrawingCreation(csvFilePath As String)` *(hidden)* | `void` |  |
| `GetSysColor(Index As Int)` | `ULong` | Get a non-skinned/themed OS system color |
