<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / TableGroup

## TableGroup

*dispinterface* · `{3F12A8B0-4DB7-498C-BB7C-A6542CC91E73}`

An object in the Groups object collection.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Gets or sets the name of the table group. |
| `value` | `String` | read/write | Gets or sets the value in the group by column for the members of this group. |
| `SortByColumn` | `Long` | read/write | Gets or sets the column by which to sort the group. |
| `SortAscending` | `Boolean` | read/write | Gets or sets whether to sort ascending (true) or descending (false). |
| `ShowHeader` | `Boolean` | read/write | Gets or sets whether to show the group header in the table. |
| `NumberOfHeaderRows` | `Long` | read/write | Gets or sets the number of header rows in this group. |
| `HeaderCell(HeaderRowIndex As Variant, ColumnIndex As Variant)` | [TableCell*](TableCell.md) | read-only | Gets the first cell where the table group is positioned on the table. |

