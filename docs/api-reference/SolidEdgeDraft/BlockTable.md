<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / BlockTable

## BlockTable

*dispinterface* · `{1A23E531-6F1C-4616-AD40-ADBBB03308D1}`

Represents an occurrence of a BlockTable in a Draft document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `SavedSettings` | `String` | write-only | Returns the saved settings for the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `IsUpToDate` | `Boolean` | read-only | Specifies whether or not the Block Table is up to date with respect to the Blocks it references. |
| `Cell(RowIndex As Variant, ColumnIndex As Variant)` | [TableCell*](TableCell.md) | read-only | Gets the cell object which is the intersection of a row and column. |
| `ColumnHeaderPosition` | [TitlePosition](enums.md#titleposition) | read/write | Gets or sets column header position. |
| `Columns` | [TableColumns*](TableColumns.md) | read-only | Gets the columns collection |
| `Margin` *(hidden)* | `Double` | read/write | Gets or sets the margin between the text and cell border. |
| `MaximumRows` *(hidden)* | `Long` | read/write | Gets or sets the maximum rows per page. |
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
| `NumberOfHeaderRows` | `Long` | read/write | Gets or sets the number of header rows. |
| `MaximumRowsFirstPage` | `Long` | read/write | Gets or sets the maximum rows on first page. |
| `MaximumRowsAdditionalPages` | `Long` | read/write | Gets or sets the maximum height of additional pages. |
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
| `TitleFixedRowHeight` | `Double` | read/write | Gets or sets fixed row height for title rows. |
| `ItemNumberStart` | `Long` | read/write | Gets and sets the starting item number. |
| `ItemNumberIncrement` | `Long` | read/write | Gets and sets the increment amount for item numbers. |
| `MarkUnballoonedItems` | `Boolean` | read/write | Gets and sets the option to mark unballooned items. |
| `MarkUnballoonedItemsString` | `String` | read/write | Gets and sets the mark unballooned items string. |
| `RenumberAccordingToSortOrder` | `Boolean` | read/write | Gets and sets the option to renumber according to sort order. |
| `ConvertDeletedBlocksIntoUserDefinedRows` | `Boolean` | read/write | Gets and sets the option to convert deleted rows into user defined rows. |
| `ListType` | [BlockTableType](enums.md#blocktabletype) | read/write | Type of Block Table. |
| `ListBlockOnSeparateRow` | `Boolean` | read/write | Gets and sets the option to list block on separate row for Block view list. |
| `UseSameItemNumberForBlockViews` | `Boolean` | read/write | Gets and sets the option to use same item number for all block views. |
| `ListByBlockOccurrence` | `Boolean` | read/write | Gets and sets the option to list by occurrence. |
| `ListBlockOrBlockViewOnSeparateRow` | `Boolean` | read/write | Gets and sets the option to list block or block view on separate row. |
| `ListNestedBlocks` | `Boolean` | read/write | Gets and sets the option to list nested blocks. |
| `ListAllNestedBlocksSeparately` | `Boolean` | read/write | Gets and sets the option to list all nested blocks separately. |
| `ListWithNestedStructure` | `Boolean` | read/write | Gets and sets the option to list blocks with nested structure. |
| `UseLevelBasedItemNumbers` | `Boolean` | read/write | Gets and sets the option to use level based item numbers. |
| `MarginHorizontal` | `Double` | read/write | Gets or sets the horizontal margin between the text and cell border. |
| `MarginVertical` | `Double` | read/write | Gets or sets the vertical margin between the text and cell border. |
| `Name` | `String` | read-only | Get the unique identifier |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Update()` | `void` | Updates the referenced object. |
| `CopyToClipboard()` | `void` | Copies the referenced BlockTable object to the operating system clipboard. |
| `SourceBlocks([out] ppBlocks As SAFEARRAY(Object)*)` | `void` | Returns the source Block object(s) for the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `SetOrigin(x As Double, y As Double)` | `void` | Sets the origin position of the Table. |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Gets the origin position of the Block Table. |
| `GetListOfSavedSettings([out] NumSavedSettings As Long*, [in,out] ListOfSavedSettings As SAFEARRAY(String)*)` | `void` | Gets list of available saved settings. |
| `ConvertToTable()` | `void` | Convert Block Table to Table. |
