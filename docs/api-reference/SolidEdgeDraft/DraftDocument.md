<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DraftDocument

## DraftDocument

*dispinterface* · `{016B11FB-CDC0-11CE-A035-08003601E53B}`

Represents the data file that typically contains drafting information, such as part and assembly views, dimensions, annotation, and so forth.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `FullName` | `String` | read-only | Returns the name and path of the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Parent` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the parent object for the referenced object. |
| `Path` | `String` | read-only | Returns the directory path name of the referenced document. |
| `ReadOnly` | `Boolean` | read/write | Specifies whether or not the referenced document has been opened as read-only. |
| `RoutingSlip` | `Object` | read-only | Returns the RoutingSlip object for the referenced document. |
| `SelectSet` | [SelectSet*](../SolidEdgeFramework/SelectSet.md) | read-only | Returns the current selection set for the referenced document. |
| `SummaryInfo` | `Object` | read-only | Returns a SheetSummaryInfo object to provide access to descriptive properties for the referenced document. |
| `Windows` | [Windows*](../SolidEdgeFramework/Windows.md) | read-only | Returns the Windows collection object. |
| `Properties` | `Object` | read-only | For document objects, returns the PropertiesCollection colletion object.  For Variables, sets and returns the variable properties. |
| `IsTemplate` | `Boolean` | read/write | Specifies whether or not the referenced document is a template. |
| `Status` | [DocumentStatus](../SolidEdgeFramework/enums.md#documentstatus) | read/write | Returns the status of the specified object. |
| `UnitsOfMeasure` | [UnitsOfMeasure*](../SolidEdgeFramework/UnitsOfMeasure.md) | read-only | Returns the UnitsOfMeasure object for the referenced document. |
| `ActiveSketch` | `Object` | read-only | Returns the active Sketch object. |
| `Type` | [DocumentTypeConstants](../SolidEdgeFramework/enums.md#documenttypeconstants) | read-only | Specifies the type of the object being referenced. |
| `DocumentEvents` | [DocumentEvents*](../SolidEdgeFramework/DocumentEvents.md) | read-only | Returns the DocumentEvents object for the referenced document object. |
| `RootStorage` | `IUnknown` | read-only | Returns the IUnknown pointer to the object implementing the root storage of the referenced document. |
| `AddInsStorage(Name As String, grfMode As Long)` | `IUnknown` | read-only | Returns an IUnknown pointer to the object that implements the IStorage corresponding to the add-in substorage for the referenced object. |
| `Dirty` | `Boolean` | read/write | Specifies whether or not the referenced document has been modified since the last time it was saved. |
| `AttributeQuery` | [AttributeQuery*](../SolidEdgeFramework/AttributeQuery.md) | read-only | Returns the AttributeQuery object. |
| `CreatedVersion` | `String` | read-only | Returns the version of Solid Edge that was used to create the referenced document. |
| `LastSavedVersion` | `String` | read-only | Returns the version of Solid Edge that was used the last time the referenced document was saved. |
| `HighlightSets` | [HighlightSets*](../SolidEdgeFramework/HighlightSets.md) | read-only | Returns the HighlightSets collection object for the referenced document object. |
| `InPlaceActivated` | `Boolean` | read-only | Specifies whether or not the referenced document is in-place activated. |
| `UndoSteps` | `Long` | read/write |  |
| `IsInsightFile` | `Boolean` | read-only | Returns indication of whether the file is an Insight managed file. |
| `NamedViews` | [NamedViews*](../SolidEdgeFramework/NamedViews.md) | read-only | Returns the NamedViews automation object. |
| `Variables` | `Object` | read-only | Returns the Variables collection object for the referenced document. |
| `Sheets` | [Sheets*](Sheets.md) | read-only | Returns a collection of sheets that belong to the referenced object. |
| `Sections` | [Sections*](Sections.md) | read-only | Returns the Sections collection object for the referenced document.  Sheets are grouped into sections: WorkingSection, BackgroundSection, and 2dModelSection. |
| `ActiveSheet` | [Sheet*](Sheet.md) | read-only | Returns the active Sheet object. |
| `ActiveSection` | [Section*](Section.md) | read-only | Returns the active sheet's Section object.  Sheets are grouped into sections: WorkingSection, BackgroundSection, and 2dModelSection. |
| `ActiveSectionType` | [SheetSectionTypeConstants](enums.md#sheetsectiontypeconstants) | read-only | Specifies the type of Section that the active sheet is a member of. |
| `LinearStyles` | `Object` | read-only | Returns the LinearStyles collection object for the referenced document. |
| `SmartFrame2dStyles` | `Object` | read-only | Returns the SmartFrames2d collection object for the referenced document. |
| `TextStyles` | `Object` | read-only | Returns the TextStyles collection object for the referenced document. |
| `TextCharStyles` | `Object` | read-only | Returns the TextCharStyles collection object for the referenced document. |
| `FillStyles` | `Object` | read-only | Returns the FillStyles collection object for the referenced document. |
| `HatchPatternStyles` | `Object` | read-only | Returns the HatchPatternStyles collection object for the referenced document. |
| `DimensionStyles` | `Object` | read-only | Returns the DimensionStyles collection object for the referenced document. |
| `SymbolProperties` | `Object` | read-only | Returns the SymbolProperties collection object for the referenced document. |
| `ModelLinks` | [ModelLinks*](ModelLinks.md) | read-only | Returns the ModelLinks collection object for the referenced document. |
| `FeatureControlFrameDataSets` | [FeatureControlFrameDataSets*](../SolidEdgeFrameworkSupport/FeatureControlFrameDataSets.md) | read-only | Returns the FeatureControlFrameDataSets collection object for the referenced document. |
| `SurfaceFinishSymbolDataSets` | [SurfaceFinishSymbolDataSets*](../SolidEdgeFrameworkSupport/SurfaceFinishSymbolDataSets.md) | read-only | Returns the SurfaceFinishSymbolDataSets collection object for the referenced document. |
| `WeldSymbolDataSets` | [WeldSymbolDataSets*](../SolidEdgeFrameworkSupport/WeldSymbolDataSets.md) | read-only | Returns the WeldSymbolDataSets collection object for the referenced document. |
| `PartsLists` | [PartsLists*](PartsLists.md) | read-only | Returns the associated PartsLists object for the referenced DraftDocument object. |
| `DrawingViewEvents` | [DrawingViewEvents*](../SolidEdgeFramework/DrawingViewEvents.md) | read-only | Returns the DrawingViewEvents object for the referenced DraftDocument object. |
| `ActivePrintingSheet` | [Sheet*](Sheet.md) | read-only | Returns the Sheet object currently being printed. |
| `HoleTables` | [HoleTables*](HoleTables.md) | read-only | Returns the HoleTables collection object. |
| `MaintainRelationships` | `Boolean` | read/write | Returns whether maintain relationships is enabled or disabled |
| `PartsListEvents` | [PartsListEvents*](../SolidEdgeFramework/PartsListEvents.md) | read-only | Contains the AfterUpdate event. |
| `DashStyles` | `Object` | read-only |  |
| `QuicksheetTemplateCount` | `Long` | read-only | Returns the count of Quicksheet drawing views. |
| `Blocks` | [Blocks*](Blocks.md) | read-only | Returns the collection of blocks in the document. |
| `Tables` | [Tables*](Tables.md) | read-only | Returns the collection of user tables in the document. |
| `InactiveDrawingViewMode` | `Boolean` | read/write | Sets and returns the inactive drawing view mode on the document. |
| `DraftBendTables` | [DraftBendTables*](DraftBendTables.md) | read-only | Returns the associated DraftBendTables object for the referenced DraftDocument object. |
| `DraftBendTableEvents` | [DraftBendTableEvents*](../SolidEdgeFramework/DraftBendTableEvents.md) | read-only | Contains the AfterUpdate event. |
| `FilePreferences` | [DraftFilePreferences*](DraftFilePreferences.md) | read-only | Get and set file level preferences. |
| `DrawingViewStyles` | [DrawingViewStyles*](../SolidEdgeFrameworkSupport/DrawingViewStyles.md) | read-only | Returns the DrawingViewStyles collection object for the referenced document. |
| `DisplayRelationshipHandles` | `Boolean` | read/write | Sets and returns whether or not relationship handles are displayed. |
| `DisplayAlignmentIndicator` | `Boolean` | read/write | Sets and returns whether or not the alignment indicator is displayed. |
| `ConnectorTables` | [ConnectorTables*](ConnectorTables.md) | read-only | Returns the associated ConnectorTables object for the referenced DraftDocument object. |
| `ConnectorTableEvents` | [ConnectorTableEvents*](../SolidEdgeFramework/ConnectorTableEvents.md) | read-only | Contains the AfterUpdate event. |
| `SheetGroups` | `Object` | read-only | Returns a collection of working sheet groups. |
| `BlockTables` | [BlockTables*](BlockTables.md) | read-only | Returns the associated BlockTables object for the referenced DraftDocument object. |
| `BlockTableEvents` | [BlockTableEvents*](../SolidEdgeFramework/BlockTableEvents.md) | read-only | Contains the AfterUpdate event. |
| `TableStyles` | [TableStyles*](../SolidEdgeFrameworkSupport/TableStyles.md) | read-only | Returns the TableStyles collection. |
| `FOPTables` | [FOPTables*](FOPTables.md) | read-only | Returns the associated FOPTables object for the referenced DraftDocument object. |
| `ConductorTables` | [ConductorTables*](ConductorTables.md) | read-only | Returns the associated ConductorTables object for the referenced DraftDocument object. |
| `ToleranceTables` | [ToleranceTables*](ToleranceTables.md) | read-only | Returns the associated ToleranceTables object for the referenced DraftDocument object. |
| `HoleTables2` | [HoleTables2*](HoleTables2.md) | read-only | Returns the associated HoleTables2 object for the referenced DraftDocument object. |
| `LocateBackgroundSheetGeometry` | `Boolean` | read/write | Sets and returns whether or not background sheet geometry is locatable from working sheet. |
| `MaintainAlignmentSet` | `Boolean` | read/write | Sets and returns the option to Maintain Alignement Set. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Activate()` | `void` | Makes the referenced object the active one. |
| `Close([SaveChanges As Variant], [FileName As Variant], [RouteWorkbook As Variant])` | `void` | Closes the referenced object. |
| `PrintOut([Printer As Variant], [NumCopies As Variant], [Orientation As Variant], [PaperSize As Variant], [Scale As Variant], [PrintToFile As Variant], [OutputFileName As Variant], [PrintRange As Variant], [Sheets As Variant], [ColorAsBlack As Variant], [Collate As Variant])` | `void` | Prints the contents of the referenced object. |
| `Save()` | `void` | Saves the referenced object. |
| `SaveAs(NewName As String, [IsATemplate As Variant], [FileFormat As Variant], [ReadOnlyEnforced As Variant], [ReadOnlyRecommended As Variant], [NewStatus As Variant], [CreateBackup As Variant], [UpdateLinkInContainer As Variant], [UpdateAllLinksInContainer As Variant])` | `void` | Saves the referenced document to a new name, directory, or format. |
| `SaveCopyAs(Name As String)` | `void` | Saves a copy of the referenced document to a file without modifying the open document. |
| `SaveAsJT(NewName As String, [Include_PreciseGeom As Variant], [Prod_Structure_Option As Variant], [Export_PMI As Variant], [Export_CoordinateSystem As Variant], [Export_3DBodies As Variant], [NumberofLODs As Variant], [JTFileUnit As Variant], [Write_Which_Files As Variant], [Use_Simplified_TopAsm As Variant], [Use_Simplified_SubAsm As Variant], [Use_Simplified_Part As Variant], [EnableDefaultOutputPath As Variant], [IncludeSEProperties As Variant], [Export_VisiblePartsOnly As Variant], [Export_VisibleConstructionsOnly As Variant], [RemoveUnsafeCharacters As Variant], [ExportSEPartFileAsSingleJTFile As Variant])` | `void` | Saves the referenced document to JT format with specified options. |
| `SaveAsBIDM(FilePath As String, DocumentNumber As String, Revision As String, Title As String)` | `String` | Saves the referenced document to a new name using document number and revision. |
| `ReviseBIDM(FilePath As String, Revision As String, Title As String)` | `String` | Revise the referenced document to a new name using revision. |
| `SendMail([Recipients As Variant], [Subject As Variant], [ReturnReceipt As Variant])` | `void` | Distributes the referenced document using the installed electronic mail system. |
| `EditProperties()` | `void` | Displays the EditProperties dialog box to allow the user to interactively set and view various properties of the referenced document object. |
| `SeekWriteAccess([out] WriteAccess As Boolean*)` | `void` | Seeks write access to the document if it is available. |
| `CreatePreview()` | `void` |  |
| `SeekReadOnlyAccess([out] ReadOnlyAccess As Boolean*)` | `void` |  |
| `ImportStyles2(StyleType As seStyleTypeConstants, bReplace As Boolean, pSrcDocument As Object)` | `void` | Copies styles of the specified type from the specified document. If bReplace is False, only styles that do not already exist will be copied. |
| `GetRegisteredCustomPropertiesBiDM([out] varPropInfo As Variant*)` | `void` | Returns all registered custom property information for active document. |
| `SaveAsWithCustomPropertiesBIDM(FilePath As String, DocumentNumber As String, Revision As String, Title As String, varPropInfo As Variant)` | `String` | Saves the referenced document to a new name using document number and revision and set custom properties. |
| `ReviseWithCustomPropertiesBIDM(FilePath As String, Revision As String, Title As String, varPropInfo As Variant)` | `String` | Revise the referenced document to a new name using revision and set custom properties. |
| `SaveAsPRC(FileName As String)` | `void` | Saves the referenced document to PRC format. |
| `NewWindow([NewWindowOptions As Variant], [Environment As Variant])` | `Variant` | Creates a new window that contains the referenced document. |
| `DimensionTrackerStatistics([out] ChangedDimCount As Long*, [out] DetachedDimCount As Long*)` | `void` | Returns the number of dimensions that are changed or detached during drawing view update |
| `GetGlobalParameter(Parameter As DraftGlobalConstants, [out] value As Variant*)` | `void` | Returns the setting of a specified global parameter for the referenced Application or document object. |
| `SetGlobalParameter(Parameter As DraftGlobalConstants, value As Variant)` | `void` | Sets the value of a specified global parameter for the referenced Application or document object. |
| `AnnotationTrackerStatistics([out] ChangedAnnotationCount As Long*, [out] DetachedAnnotationCount As Long*)` | `void` | Returns the number of Annotations, Hole Tables and Parts Lists that are changed or detached during drawing view update |
| `UpdatePropertyTextDisplay()` | `void` | Refresh the display of the property text |
| `UpdatePropertyTextCacheAndDisplay()` | `void` | Update the property text cache and Refresh the display |
| `PopulateQuicksheetTemplate(FileName As String)` | `void` | Populates the existing Quicksheet template drawing views with the model specified. |
| `DimensionTrackerStatisticsEx([out] ChangedAnnotationCount As Long*, [out] ChangedDimensionCount As Long*, [out] DetachedAnnotationCount As Long*, [out] DetachedDimensionCount As Long*, [out] AnnotationsReattachedToAvailableGeometry As Long*, [out] DimensionsReattachedToAvailableGeometry As Long*)` | `void` | Returns the number of dimensions and annotations that are changed or detached or rebound during drawing view update |
| `DimensionTrackerNumEntries([out] NumberOfEntries As Long*)` | `void` |  |
| `DimensionTrackerEntry(Entry As Long, [out] BalloonID As Long*, [out] pObject As Object*, [out] ReasonCode As DimensionTrackerReasonCode*, [out] PreviousValue As Double*, [out] CurrentValue As Double*, [out] SheetName As String*)` | `void` |  |
| `GoalSeek(NameTargetVariable As String, NameVariableToChange As String, dTargetValue As Double, dTimeLimitInSecs As Double, NumIterationsLimit As Long, [out] dTimeElapsed As Double*, [out] NumIterations As Long*, [out] TimeLimitExceeded As Boolean*, [out] IterationsLimitExceeded As Boolean*)` | `void` |  |
| `PrintOutEx([Printer As Variant], [NumCopies As Variant], [Orientation As Variant], [PaperSize As Variant], [Scale As Variant], [PrintToFile As Variant], [OutputFileName As Variant], [PrintRange As Variant], [Sheets As Variant], [ColorAsBlack As Variant], [Collate As Variant], [ScaleLineWidths As Variant], [ScaleLineTypes As Variant], [UsePrinterClipping As Variant])` | `void` | Prints the contents of the referenced object. |
| `GetObjectFromKey(Key As String)` | `Object` | Returns the object associated with the specified key. |
| `ClearAllDimensionTrackerEntries()` | `void` | Clears all dimension tracker entries. |
| `SetFilenameForDVWizard(FileName As String)` | `void` | Sets the file name to be used by the Drawing View wizard. The Drawing View wizard will clear this value. |
| `SetSymbolFileOrigin(XOrigin As Double, YOrigin As Double)` | `void` | Sets the origin used when the draft file is placed as a embedded or linked symbol. |
| `GetSymbolFileOrigin(pxOrigin As Double*, pyOrigin As Double*)` | `void` | Gets the origin used when the draft file is placed as a embedded or linked symbol. This function will fail if no origin has been defined. |
| `UpdateRetrievedDimensionsAndAnnotations()` | `void` | Updates the Out Of Date retrieved Dimensions and Annotations |
| `UpdateAll(bForceUpdate As Boolean)` | `void` | Update all the objects associated with the draft document. |
| `CollectDataFromDraft(bFolderName As String, blogFilePath As String, bcsvFilePath As String, bExtractOnlyDraftFeatures As Boolean)` *(hidden)* | `void` | Collect training data of Draft |
| `CollectDataFromDraftEx(bFolderName As String, blogFilePath As String, bcsvFilePath As String, bExtractOnlyDraftFeatures As Boolean, bExtractDataForDimension As Boolean, bExtractDataForDimensionAndOtherViews As Boolean)` *(hidden)* | `Boolean` | Collect training data of Draft |
| `CollectDataFromDraftEx1(bFolderName As String, blogFilePath As String, bcsvFilePath As String, bExtractOnlyDraftFeatures As Boolean, bExtractDataForDimension As Boolean, bExtractDataForDimensionAndOtherViews As Boolean, eDataCollectionFlag As CollectDataFlag)` *(hidden)* | `Boolean` | Collect training data of Draft |
