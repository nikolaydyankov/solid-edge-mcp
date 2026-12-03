<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / TableColumn

## TableColumn

*dispinterface* · `{159EFE68-473C-4434-B795-A44BE29F7D12}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `DataAlignment` *(hidden)* | [TextHorizontalAlignmentConstants](../SolidEdgeFrameworkSupport/enums.md#texthorizontalalignmentconstants) | read/write | Gets or sets the horizontal alignment of the data. |
| `Header` *(hidden)* | `String` | read/write | Gets or sets the header text. |
| `HeaderAlignment` *(hidden)* | [TextHorizontalAlignmentConstants](../SolidEdgeFrameworkSupport/enums.md#texthorizontalalignmentconstants) | read/write | Gets or sets the horizontal alignment of the header. |
| `Index` | `Long` | read-only | Gets the column index. |
| `Show` | `Boolean` | read/write | Gets or sets whether to show the column. |
| `SortAscending` | `Boolean` | read/write | Gets or sets whether to sort the column ascending or descending. |
| `SortPrecedence` | `Long` | read/write | Gets or sets the sort precedence of the column. |
| `Width` | `Double` | read/write | Gets or sets the width of the column. |
| `CurrentHeaderRow` | `Long` | write-only | Gets or sets the active header row for editing. |
| `HeaderRowValue` | `String` | read/write | Gets or sets the current column header row contents. |
| `HeaderRowHorizontalAlignment` | [TextHorizontalAlignmentConstants](../SolidEdgeFrameworkSupport/enums.md#texthorizontalalignmentconstants) | read/write | Gets or sets the horizontal alignment of the current header row text. |
| `HeaderRowVerticalAlignment` | [TextVerticalAlignmentConstants](../SolidEdgeFrameworkSupport/enums.md#textverticalalignmentconstants) | read/write | Gets or sets the vertical alignment of the current header row text. |
| `HeaderRowOrientation` | [TableTextOrientation](enums.md#tabletextorientation) | read/write | Gets or sets the orientation of the header row. |
| `HeaderRowFitToWidth` | `Boolean` | read/write | Gets or sets whether to fit the current header row text to the width of the column. |
| `HeaderRowMergeWithNext` | `Boolean` | read/write | Gets or sets whether to merge the current column header with the next. |
| `DataHorizontalAlignment` | [TextHorizontalAlignmentConstants](../SolidEdgeFrameworkSupport/enums.md#texthorizontalalignmentconstants) | read/write | Gets or sets the horizontal alignment of the text in the column. |
| `DataVerticalAlignment` | [TextVerticalAlignmentConstants](../SolidEdgeFrameworkSupport/enums.md#textverticalalignmentconstants) | read/write | Gets or sets the vertical alignment of the text in the column. |
| `DataFitToWidth` | `Boolean` | read/write | Gets or sets whether to fit the column text to the width of the column. |
| `PropertyText` | `String` | read/write | Gets or sets the column definition text.  This is used as the template for filling out each row of this column. |
| `DataMergeCellsWithSameValue` | `Boolean` | read/write | Gets or sets the option to merge cells with the same value. |
| `HeaderRowFontName` | `String` | read/write | Gets or sets the font name of the current column header row. |
| `HeaderRowFontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write | Gets or sets the font style of the current column header row. |
| `HeaderRowUnderline` | `Boolean` | read/write | Gets or sets the underline of the current column header. |
| `DataFontName` | `String` | read/write | Gets or sets the font name of the text in the column. |
| `DataFontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write | Gets or sets the font style of the text in the column. |
| `DataUnderline` | `Boolean` | read/write | Gets or sets the underline of the text in the column. |
| `HeaderRowHeight` | `Double` | read-only | Gets the row height of the current column header row. |
| `HeaderRowFontSize` | `Double` | read-only | Gets the font size of the current column header row. |
| `HeaderRowMergeWithNextVerticalCell` | `Boolean` | read/write | Gets or sets whether to vertically merge the current column header with the next. |
| `DataFontSize` | `Double` | read-only | Gets the font size of the current column data row. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
