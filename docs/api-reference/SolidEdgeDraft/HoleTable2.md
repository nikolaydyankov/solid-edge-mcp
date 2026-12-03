<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / HoleTable2

## HoleTable2

*dispinterface* · `{B88C5970-D797-479B-A8B7-584BE089F187}`

Represents an occurrence of a Hole Table 2 in a Draft document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `OriginCount` | `ULong` | read-only | Gets number of origins in the Hole Table 2. |
| `SavedSettings` | `String` | write-only | Returns the saved settings for the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `IsUpToDate` | `Boolean` | read-only | Specifies whether or not the Hole Table 2 is up to date with respect to the Hole Features/Circular Geometries/Drawing View it references. |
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
| `MarginHorizontal` | `Double` | read/write | Gets or sets the horizontal margin between the text and cell border. |
| `MarginVertical` | `Double` | read/write | Gets or sets the vertical margin between the text and cell border. |
| `ListByOrigin` | `Boolean` | read/write | Gets and sets the option to list the holes by the origin. |
| `ListEachHole` | `Boolean` | read/write | Gets and sets the option to list the each hole by the size. |
| `ListEachHoleSize` | `Boolean` | read/write | Gets and sets the option to list the each hole size. |
| `ShowOriginOrGroupName` | `Boolean` | read/write | Gets and sets the option to show or hide the origin/group name in the table. |
| `RenumberOnUpdate` | `Boolean` | read/write | Gets and sets the option which specifies whether to renumber or to not after table update. |
| `KeepDeletedHoles` | `Boolean` | read/write | Gets and sets the option which specifies that the hole numbers will not renumber when the table updates and a blank row will remain. |
| `ShowIndexOnBlankRows` | `Boolean` | read/write | Gets and sets the option which specifies that the hole numbers will not renumber when the table updates and deleted hole index will be shown on blank row. |
| `CenterMark` | `Boolean` | read/write | Gets and sets the option to enable or disable the display of center mark. |
| `CenterMarkProjectionLines` | `Boolean` | read/write | Gets and sets the option to enable or disable the display of center mark projection lines. |
| `ShowAnnotation` | `Boolean` | read/write | Gets and sets the option to enable or disable the display of the annotations. |
| `AnnotationPosition` | [HoleTableAnnotPosition](enums.md#holetableannotposition) | read/write | Gets and sets the option which specifies the quadrant to display the annotations relative to the circles or holes. |
| `AnnotationOffset` | `Double` | read/write | Gets and sets the distance of the annotation from the center of circle or hole. |
| `AnnotationDelimeterType` | [HoleTableDelimiterType](enums.md#holetabledelimitertype) | read/write | Gets and sets the delimiter type for hole annotations. |
| `Leader` | `Boolean` | read/write | Gets and sets the option to enable or disable the display of annotation leader. |
| `BreakLine` | `Boolean` | read/write | Gets and sets the option to enable or disable the display of leader break line. |
| `SmartDepthHoleThru` | `String` | read/write | Sets and returns hole table 2 SmartDepth string for through holes. |
| `SmartDepthHoleFinite` | `String` | read/write | Sets and returns hole table 2 SmartDepth string for finite holes. |
| `SmartDepthThreadThru` | `String` | read/write | Sets and returns hole table 2 SmartDepth string for through threads. |
| `SmartDepthThreadFinite` | `String` | read/write | Sets and returns hole table 2 SmartDepth string for finite threads. |
| `PrimaryLinearUnits` | [HoleTable2PrimaryLinearUnit](enums.md#holetable2primarylinearunit) | read/write | Sets and returns the dimensioning unit separate from the working units of the file. |
| `PrimaryLinearDecimalRoundOff` | [HoleTable2DecimalRoundOffTypeConstants](enums.md#holetable2decimalroundofftypeconstants) | read/write | Sets and returns the accuracy for the primary decimal value. |
| `PrimaryDelimiter` | [HoleTableDelimiterType](enums.md#holetabledelimitertype) | read/write | Sets and returns the delimiter for the referenced object. |
| `PrimaryAngularUnits` | [HoleTable2AngularUnit](enums.md#holetable2angularunit) | read/write | Sets and returns the angular dimensioning unit separate from the working units of the file. |
| `PrimaryAngularDMSRoundOff` | [HoleTable2DMSRoundOffTypeConstants](enums.md#holetable2dmsroundofftypeconstants) | read/write | Sets and return the angular round off when angular units is set to Deg-Min-Sec. |
| `PrimaryAngularDecimalRoundOff` | [HoleTable2DecimalRoundOffTypeConstants](enums.md#holetable2decimalroundofftypeconstants) | read/write | Sets and returns the angular round-off when angular units is set to degrees or radians and round off type is set to decimal. |
| `PrimaryLeadingZeros` | `Boolean` | read/write | Specifies whether or not the primary leading zeros are on. |
| `PrimaryTrailingZeros` | `Boolean` | read/write | Specifies whether or not primary trailing zeros are on. |
| `HoleTableType` | [HoleTableType](enums.md#holetabletype) | read-only | Gets the hole table type for for the Hole Table 2. |
| `ShowHoleTableOrigin` | `Boolean` | read/write | Show Origin on drawing for Hole Table 2 . |
| `Name` | `String` | read-only | Get the unique identifier |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddNewXYorigin(pElement As IUnknown)` *(hidden)* | `void` | Add a new XY origin for the Hole Table 2. |
| `AddNewXYoriginEx(pElement As IUnknown, KeyPointIndex As KeypointIndexConstants)` | `void` | Add a new XY origin for the Hole Table 2. |
| `AddHole(pElement As IUnknown, Index As Variant)` | `void` | Add a hole to the Hole Table 2. |
| `RemoveXYorigin(Index As Variant)` | `void` | Removes XY origin from the Hole Table 2. |
| `RemoveHole(pElement As IUnknown)` | `void` | Removes hole from the Hole Table 2. |
| `AttachDrawingView(DrawingView As DrawingView*)` | `void` | Attaches a Drawing View to the Hole Table 2. |
| `GetHoles(Index As Variant, [out] ppHoles As SAFEARRAY(Object)*)` | `void` | Gets Holes corresponding to a origin in the Hole Table 2. |
| `Update()` | `void` | Updates the referenced object. |
| `CopyToClipboard()` | `void` | Copies the referenced Hole Table 2 object to the operating system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `SetOrigin(x As Double, y As Double)` | `void` | Sets the origin position of the Table. |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Gets the origin position of the Hole Table 2. |
| `GetListOfSavedSettings([out] NumSavedSettings As Long*, [in,out] ListOfSavedSettings As SAFEARRAY(String)*)` | `void` | Gets list of available saved settings. |
| `ConvertToTable()` | `void` | Convert Hole Table 2 to Table. |
| `GetHoleTableCalloutText(calloutType As HoleTableCalloutType, holeType As HTHoleTypeConstants, [out] pCalloutText As String*)` | `void` | Returns the hole table 2 callout string according to input callout and hole type. |
| `SetHoleTableCalloutText(calloutType As HoleTableCalloutType, holeType As HTHoleTypeConstants, CalloutText As String)` | `void` | Sets the hole table 2 callout string according to input callout and hole type. |
| `GetXYorigin(Index As Variant, [out] pElement As IUnknown*, [out] KeyPointIndex As KeypointIndexConstants*)` | `void` | Get XY origin's parent and keypoint for the Hole Table 2. |
