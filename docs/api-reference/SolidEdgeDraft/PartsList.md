<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / PartsList

## PartsList

*dispinterface* · `{86F045DD-AD81-11D3-A431-0004AC9695CB}`

Represents an occurrence of a PartsList in a Draft document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `AssemblyFileName` | `String` | read-only | Returns the file name of the associated assembly document for the referenced PartsList object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ModelLink` | [ModelLink*](ModelLink.md) | read-only | Returns the ModelLink object for the referenced object. |
| `SavedSettings` | `String` | write-only | Returns the saved settings for the referenced object. |
| `IsUpToDate` | `Boolean` | read-only | Specifies whether or not the parts list is up to date with respect to the 3d model it references. |
| `Cell(RowIndex As Variant, ColumnIndex As Variant)` | [TableCell*](TableCell.md) | read-only | Gets the cell object which is the intersection of a row and column. |
| `ColumnHeaderPosition` | [TitlePosition](enums.md#titleposition) | read/write | Gets or sets column header position. |
| `Columns` | [TableColumns*](TableColumns.md) | read-only | Gets the columns collection |
| `Margin` *(hidden)* | `Double` | read/write | Gets or sets the margin between the text and cell border. |
| `MaximumRows` | `Long` | read/write | Gets or sets the maximum rows per page. |
| `PageGap` | `Double` | read/write | Gets or sets the gap between pages. |
| `ReverseDisplayOrder` | `Boolean` | read/write | Gets or sets the option to reverse display order within each page. |
| `Rows` | [TableRows*](TableRows.md) | read-only | Gets the rows collection. |
| `ShowColumnHeader` | `Boolean` | read/write | Gets or sets the option to show column headers. |
| `TableStyle` | `String` | read/write | Gets or sets the table style. |
| `Titles` | [TableTitles*](TableTitles.md) | read-only | Gets the titles collection. |
| `AnchorPoint` | [TableAnchorPoint](enums.md#tableanchorpoint) | read/write | Specifies which corner of the Table is the origin. |
| `Pages` | [TablePages*](TablePages.md) | read-only | Gets the pages collection. |
| `HeaderFixedRowHeight` | `Double` | read/write | Gets or sets fixed row height for column header rows. |
| `DataFixedRowHeight` | `Double` | read/write | Gets or sets fixed row height for data rows. |
| `MaximumHeight` *(hidden)* | `Double` | read/write |  |
| `ListType` | [PartsListType](enums.md#partslisttype) | read/write | Type of Parts List. |
| `UseAssemblyItemNumbers` | `Boolean` | read/write | Use Assembly item numbers. |
| `ShowTopAssembly` | `Boolean` | read/write | Show top assembly in Parts List. |
| `UseLevelBasedItemNumbers` | `Boolean` | read/write | Use level based item numbers in exploded list. |
| `NumberOfHeaderRows` | `Long` | read/write | Gets or sets the number of header rows. |
| `MaximumRowsFirstPage` | `Long` | read/write | Gets or sets the maximum rows on first page. |
| `MaximumRowsAdditionalPages` | `Long` | read/write | Gets or sets the maximum rows on additinal pages. |
| `MaximumHeightFirstPage` | `Double` | read/write | Gets or sets the maximum height of first page. |
| `MaximumHeightAdditionalPages` | `Double` | read/write | Gets or sets the maximum height of additional pages. |
| `CreateNewSheetsForTable` | `Boolean` | read/write | Gets or sets the option to create new sheets for each page. |
| `FirstSheetBackgroundName` | `String` | read/write | Gets or sets the name of background sheet for first page. |
| `AdditionalSheetsBackgroundName` | `String` | read/write | Gets or sets the name of background sheet for additional pages. |
| `ShowSheetBackground` | `Boolean` | read/write | Gets or sets the option to show the background sheet. |
| `MaintainSheetsWithTableSize` | `Boolean` | read/write | Gets or sets the option to delete sheet when page is removed. |
| `EnableGroups` | `Boolean` | read/write | Gets or sets teh option to enable groups. |
| `Groups` | [TableGroups*](TableGroups.md) | read-only | Gets the groups collection. |
| `WrapDataCellsToNewRow` | `Boolean` | read/write | Gets or sets the option to wrap data cells to new row. |
| `FillEndOfTableWithBlankRows` | `Boolean` | read/write | Gets or sets the option to fill end of page with blank rows. |
| `GroupByColumn` | `Long` | read/write | Gets or sets the column to group by. |
| `Active` | `Boolean` | read/write | Sets this parts list as the active parts list. |
| `ItemNumberStart` | `Long` | read/write | Gets and sets the starting item number. |
| `ItemNumberIncrement` | `Long` | read/write | Gets and sets the increment amount for item numbers. |
| `MarkUnballoonedItems` | `Boolean` | read/write | Gets and sets the option to mark unballooned items. |
| `MarkUnballoonedItemsString` | `String` | read/write | Gets and sets the mark unballooned items string. |
| `RenumberAccordingToSortOrder` | `Boolean` | read/write | Gets and sets the option to renumber according to sort order. |
| `ConvertDeletedPartsIntoUserDefinedRows` | `Boolean` | read/write | Gets and sets the option to convert deleted rows into user defined rows. |
| `Configuration` | `String` | read/write | Gets and sets the configuration |
| `ExpandWeldmentSubAssemblies` | `Boolean` | read/write | Gets and sets the option to expand weldement sub assemblies. |
| `UseUniquenessCriteria_CutLength` | `Boolean` | read/write | Gets and sets the option to use cut length in the uniquenes criteria. |
| `UseUniquenessCriteria_Mass` | `Boolean` | read/write | Gets and sets the option to use mass in the uniquenes criteria. |
| `UseUniquenessCriteria_Miter` | `Boolean` | read/write | Gets and sets the option to use miter angle in the uniquenes criteria. |
| `MarkAmbiguousValues` | `Boolean` | read/write | Gets and sets the option to mark ambiguous values. |
| `MarkAmbiguousValuesString` | `String` | read/write | Gets and sets the mark ambiguous values string. |
| `NonPlanerValues` | `Boolean` | read/write | Gets and sets the option to mark Non Planer values. |
| `NonPlanerValuesString` | `String` | read/write | Gets and sets the mark Non planer values string. |
| `EndAngleRepresentation` | [PartListEndAngleRepresentationType](enums.md#partlistendanglerepresentationtype) | read/write | Gets and sets End Angle Representation type. |
| `UseUniquenessCriteria_AngleOrientation` | `Boolean` | read/write | Gets and sets the option to use Orientation of frame in the uniqueness criteria (only gets set when Miter is set) . |
| `TotalLengthPartsList` | `Boolean` | read/write | Gets and sets the total length parts list option. |
| `TotalLengthPartsList_ItemNumberSeparator` | `String` | read/write | Gets and sets the item number separator for the total length parts list. |
| `PipeRoughCutEndClearance` | `Double` | read/write | Gets and sets the pipe rough cut end clearance. |
| `FrameRoughCutEndClearance` | `Double` | read/write | Gets and sets the frame rough cut end clearance. |
| `TitleFixedRowHeight` | `Double` | read/write | Gets or sets fixed row height for title rows. |
| `MarginHorizontal` | `Double` | read/write | Gets or sets the horizontal margin between the text and cell border. |
| `MarginVertical` | `Double` | read/write | Gets or sets the vertical margin between the text and cell border. |
| `UseUniquenessCriteria_TubeFlatLength` | `Boolean` | read/write | Gets and sets the option to use tube flat length in the uniqueness criteria. |
| `UseUniquenessCriteria_TubeMass` | `Boolean` | read/write | Gets and sets the option to use tube mass in the uniqueness criteria. |
| `MarkAmbiguousValuesForTube` | `Boolean` | read/write | Gets and sets the option to mark ambiguous values for tube occurrence. |
| `MarkAmbiguousValuesStringForTube` | `String` | read/write | Gets and sets the mark ambiguous values string for tube occurrence. |
| `ZeroQuantity` | `Boolean` | read/write | Gets and sets the Zero Quantity value |
| `ZeroQuantityString` | `String` | read/write | Gets and sets the Zero Quantity String |
| `Name` | `String` | read-only | Get the unique identifier |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Update()` | `void` | Updates the referenced object. |
| `CopyToClipboard()` | `void` | Copies the referenced PartsList object to the operating system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `SetOrigin(x As Double, y As Double)` | `void` | Sets the origin position of the Table. |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Gets the origin position of the Parts List. |
| `GetListOfSavedSettings([out] NumSavedSettings As Long*, [in,out] ListOfSavedSettings As SAFEARRAY(String)*)` | `void` | Gets list of available saved settings. |
| `ConvertToTable()` | `void` | Convert Parts List to Table. |
| `SetShowComponent(ComponentType As PartsListComponentType, ShowComponent As Boolean)` | `void` | Gets and sets the option to show the components by type. |
| `SetComponentSortPriority(ComponentType As PartsListComponentType, ComponentSortPriority As Long)` | `void` | Sets the sort order of each component type. |
| `IsFamilyOfAssemblyPartsList()` | `Boolean` | Returns whether the parts list is Family of Assembly Parts List |
| `GetAllFamilyOfAssemblyPartsListMembers(DrawingView As DrawingView*, [out] NumOfMembers As Long*, [in,out] ListOfMembers As SAFEARRAY(String)*)` | `void` | Returns all family of assembly memebers to the drawing view placed in draft |
| `GetSelectedFamilyOfAssemblyPartsListMembers([out] NumOfMembers As Long*, [in,out] ListOfMembers As SAFEARRAY(String)*)` | `void` | Gets the selected members for Family of Assembly Parts List |
| `SetSelectedFamilyOfAssemblyPartsListMembers(NumOfMembers As Long*, ListOfMembers As SAFEARRAY(String)*)` | `void` | Sets the selected members for Family of Assembly Parts List |
| `GetUniquenessCriteria_Gusset([out] UseGussetMass As Boolean*, [out] GussetPlateUniquenessCriteriaType As GussetPlateUniquenessCriteria*)` | `void` | Gets the option to use Gusset uniqueness criteria. |
| `SetUniquenessCriteria_Gusset(UseGussetMass As Boolean, GussetPlateUniquenessCriteriaType As GussetPlateUniquenessCriteria)` | `void` | Sets the option to use Gusset uniqueness criteria. |
| `GetGussetPlateNamingFormat([out] Name As String*, [out] GussetPlateNamingFormat_Param1 As GussetPlateNamingFormat*, [out] GussetPlateNamingFormat_Param2 As GussetPlateNamingFormat*, [out] GussetPlateNamingFormat_Param3 As GussetPlateNamingFormat*)` | `void` | Gets the Gusset Plate Naming format used as file name for Gussets. |
| `SetGussetPlateNamingFormat(Name As String, GussetPlateNamingFormat_Param1 As GussetPlateNamingFormat, [GussetPlateNamingFormat_Param2 As GussetPlateNamingFormat], [GussetPlateNamingFormat_Param3 As GussetPlateNamingFormat])` | `void` | Sets the Gusset Plate Naming format used as file name for Gussets. |
| `IsTableSpecifiedByHeight()` | `Boolean` | Returns whether the parts list table is specified by height |
