<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / Table

## Table

*dispinterface* · `{A3E06CFC-A7A5-43EA-AA39-0D8FC56AED7F}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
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
| `TitleFixedRowHeight` | `Double` | read/write | Gets or sets fixed row height for title rows. |
| `MarginHorizontal` | `Double` | read/write | Gets or sets the horizontal margin between the text and cell border. |
| `MarginVertical` | `Double` | read/write | Gets or sets the vertical margin between the text and cell border. |
| `Name` | `String` | read-only | Get the unique identifier |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `SetOrigin(x As Double, y As Double)` | `void` | Sets the origin position of the Table. |
| `Update()` | `void` | Updates the referenced object. |
