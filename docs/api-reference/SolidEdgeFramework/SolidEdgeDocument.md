<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SolidEdgeDocument

## SolidEdgeDocument

*dispinterface* · `{206144CB-E939-4CDC-A41D-4954AD3B0E4B}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `FullName` | `String` | read-only | Returns the name and path of the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Parent` | [Application*](Application.md) | read-only | Returns the parent object for the referenced object. |
| `Path` | `String` | read-only | Returns the directory path name of the referenced document. |
| `ReadOnly` | `Boolean` | read/write | Specifies whether or not the referenced document has been opened as read-only. |
| `RoutingSlip` | `Object` | read-only | Returns the RoutingSlip object for the referenced document. |
| `SelectSet` | [SelectSet*](SelectSet.md) | read-only | Returns the current selection set for the referenced document. |
| `SummaryInfo` | `Object` | read-only | Returns a SheetSummaryInfo object to provide access to descriptive properties for the referenced document. |
| `Windows` | [Windows*](Windows.md) | read-only | Returns the Windows collection object. |
| `Properties` | `Object` | read-only | For document objects, returns the PropertiesCollection colletion object.  For Variables, sets and returns the variable properties. |
| `IsTemplate` | `Boolean` | read/write | Specifies whether or not the referenced document is a template. |
| `Status` | [DocumentStatus](enums.md#documentstatus) | read/write | Returns the status of the specified object. |
| `UnitsOfMeasure` | [UnitsOfMeasure*](UnitsOfMeasure.md) | read-only | Returns the UnitsOfMeasure object for the referenced document. |
| `ActiveSketch` | `Object` | read-only | Returns the active Sketch object. |
| `Type` | [DocumentTypeConstants](enums.md#documenttypeconstants) | read-only | Specifies the type of the object being referenced. |
| `DocumentEvents` | [DocumentEvents*](DocumentEvents.md) | read-only | Returns the DocumentEvents object for the referenced document object. |
| `RootStorage` | `IUnknown` | read-only | Returns the IUnknown pointer to the object implementing the root storage of the referenced document. |
| `AddInsStorage(Name As String, grfMode As Long)` | `IUnknown` | read-only | Returns an IUnknown pointer to the object that implements the IStorage corresponding to the add-in substorage for the referenced object. |
| `Dirty` | `Boolean` | read/write | Specifies whether or not the referenced document has been modified since the last time it was saved. |
| `AttributeQuery` | [AttributeQuery*](AttributeQuery.md) | read-only | Returns the AttributeQuery object. |
| `CreatedVersion` | `String` | read-only | Returns the version of Solid Edge that was used to create the referenced document. |
| `LastSavedVersion` | `String` | read-only | Returns the version of Solid Edge that was used the last time the referenced document was saved. |
| `HighlightSets` | [HighlightSets*](HighlightSets.md) | read-only | Returns the HighlightSets collection object for the referenced document object. |
| `InPlaceActivated` | `Boolean` | read-only | Specifies whether or not the referenced document is in-place activated. |
| `UndoSteps` | `Long` | read/write |  |
| `IsInsightFile` | `Boolean` | read-only | Returns indication of whether the file is an Insight managed file. |
| `NamedViews` | [NamedViews*](NamedViews.md) | read-only | Returns the NamedViews automation object. |
| `Variables` | `Object` | read-only | Returns the Variables collection object for the referenced document. |
| `Blocks` | `Object` | read-only | Returns the collection of blocks in the document. |
| `GetPredefineRelationProducer` | [PredefineRelationProducer*](PredefineRelationProducer.md) | read-only | Gets the Predefine Relations Producer. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Activate()` | `void` | Makes the referenced object the active one. |
| `Close([SaveChanges As Variant], [Filename As Variant], [RouteWorkbook As Variant])` | `void` | Closes the referenced object. |
| `PrintOut([Printer As Variant], [NumCopies As Variant], [Orientation As Variant], [PaperSize As Variant], [Scale As Variant], [PrintToFile As Variant], [OutputFileName As Variant], [PrintRange As Variant], [Sheets As Variant], [ColorAsBlack As Variant], [Collate As Variant])` | `void` | Prints the contents of the referenced object. |
| `Save()` | `void` | Saves the referenced object. |
| `SaveAs(NewName As String, [IsATemplate As Variant], [FileFormat As Variant], [ReadOnlyEnforced As Variant], [ReadOnlyRecommended As Variant], [newstatus As Variant], [CreateBackup As Variant], [UpdateLinkInContainer As Variant], [UpdateAllLinksInContainer As Variant])` | `void` | Saves the referenced document to a new name, directory, or format. |
| `SaveCopyAs(Name As String)` | `void` | Saves a copy of the referenced document to a file without modifying the open document. |
| `SaveAsJT(NewName As String, [Include_PreciseGeom As Variant], [Prod_Structure_Option As Variant], [Export_PMI As Variant], [Export_CoordinateSystem As Variant], [Export_3DBodies As Variant], [NumberofLODs As Variant], [JTFileUnit As Variant], [Write_Which_Files As Variant], [Use_Simplified_TopAsm As Variant], [Use_Simplified_SubAsm As Variant], [Use_Simplified_Part As Variant], [EnableDefaultOutputPath As Variant], [IncludeSEProperties As Variant], [Export_VisiblePartsOnly As Variant], [Export_VisibleConstructionsOnly As Variant], [RemoveUnsafeCharacters As Variant], [ExportSEPartFileAsSingleJTFile As Variant])` | `void` | Saves the referenced document to JT format with specified options. |
| `SaveAsBIDM(filePath As String, DocumentNumber As String, Revision As String, Title As String)` | `String` | Saves the referenced document to a new name using document number and revision. |
| `ReviseBIDM(filePath As String, Revision As String, Title As String)` | `String` | Revise the referenced document to a new name using revision. |
| `SendMail([Recipients As Variant], [Subject As Variant], [ReturnReceipt As Variant])` | `void` | Distributes the referenced document using the installed electronic mail system. |
| `EditProperties()` | `void` | Displays the EditProperties dialog box to allow the user to interactively set and view various properties of the referenced document object. |
| `SeekWriteAccess([out] WriteAccess As Boolean*)` | `void` | Seeks write access to the document if it is available. |
| `CreatePreview()` | `void` |  |
| `SeekReadOnlyAccess([out] ReadOnlyAccess As Boolean*)` | `void` |  |
| `ImportStyles2(StyleType As seStyleTypeConstants, bReplace As Boolean, pSrcDocument As Object)` | `void` | Copies styles of the specified type from the specified document. If bReplace is False, only styles that do not already exist will be copied. |
| `GetRegisteredCustomPropertiesBiDM([out] varPropInfo As Variant*)` | `void` | Returns all registered custom property information for active document. |
| `SaveAsWithCustomPropertiesBIDM(filePath As String, DocumentNumber As String, Revision As String, Title As String, varPropInfo As Variant)` | `String` | Saves the referenced document to a new name using document number and revision and set custom properties. |
| `ReviseWithCustomPropertiesBIDM(filePath As String, Revision As String, Title As String, varPropInfo As Variant)` | `String` | Revise the referenced document to a new name using revision and set custom properties. |
| `SaveAsPRC(Filename As String)` | `void` | Saves the referenced document to PRC format. |
| `NewWindow([NewWindowOptions As Variant], [Environment As Variant])` | `Variant` | Creates a new window that contains the referenced document. |
| `SaveAs3DPrint(filePath As String, NumberOfCoordinates As Long, PositionArray As SAFEARRAY(Double)*, [NumberOfNormals As Long], [NormalArray As SAFEARRAY(Double)*], [NumberofColors As Long], [colorArray As SAFEARRAY(Long)*], [NumberofIndices As Long], [Indexarray As SAFEARRAY(Long)*], [NumberOfFaces As Long], [FaceArray As SAFEARRAY(Long)*])` *(hidden)* | `void` | Saves the referenced document to stl/3mf/stl format with specified options. |
| `SaveAsPLMXML(bstrPLMXMLFilePath As String, bstrPLMXMLINIFilePath As String)` | `void` | Saves PLMXML document |
