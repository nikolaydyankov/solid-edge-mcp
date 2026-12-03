<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DraftPrintUtility

## DraftPrintUtility

*dispinterface* · `{189E730B-B634-4B04-9465-F4EBBAF9A1DC}`

An object that is sued to print one or more Draft files.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the parent object for the referenced object. |
| `Printer` | `String` | read/write | Selected printer. The default printer will be used if not set. |
| `SheetsPerPage` | [DraftPrintSheetsPerPageConstants](enums.md#draftprintsheetsperpageconstants) | read/write | Print either single sheet or multiple sheets per page. |
| `Units` | [DraftPrintUnitsConstants](enums.md#draftprintunitsconstants) | read/write | Units of Margins and Gap - millimeters or inches. |
| `PrintAsBlack` | `Boolean` | read/write | All colors will print as black. |
| `ScaleLineWidths` | `Boolean` | read/write | Line widths will scale when printing. |
| `ScaleLineTypes` | `Boolean` | read/write | Line types will scale when printing. |
| `UsePrinterClipping` | `Boolean` | read/write | Use printer clipping algorithm. |
| `ScaleTooLarge` | [DraftPrintScaleTooLargeActionConstants](enums.md#draftprintscaletoolargeactionconstants) | read/write | This property defines what action will be taken when printing a sheet that will not fit on the selected paper size. The options are igDraftPrintScaleToFit and igDraftPrintSkipDocument. |
| `PrintToFile` | `Boolean` | read/write | Print to file. |
| `PrintToFilePath` | `String` | read/write | Path to write print files. The file names will be automatically generated. Only valid when SheetsPerPage = igSingleSheets. |
| `PrintToFileName` | `String` | read/write | Print file name including full path. Only valid when SheetsPerPage = igMultipleSheets. |
| `SingleSheetScale` | `Double` | read/write | Scale to be applied to sheets when printing. The scale cannot exceed 1.0. This scale is only used when Best Fit is False. Only valid when SheetsPerPage = igSingleSheets. |
| `Center` | `Boolean` | read/write | Sheets will be centered on page. Only valid when SheetsPerPage = igSingleSheets. |
| `AutoOrient` | `Boolean` | read/write | Set printer orientation (portrait/landscape) based on sheet dimensions. Only valid when SheetsPerPage = igSingleSheets. |
| `BestFit` | `Boolean` | read/write | Scale sheet so that it fills selected paper size. The scale cannot exceed 1.0. Only valid when SheetsPerPage = igSingleSheets. SingleSheetScale is ignored if this property is true. |
| `MultipleSheetScale` | `Double` | read/write | Scale to be applied to sheets when printing. Only valid when SheetsPerPage = igMultipleSheets. |
| `Gap` | `Double` | read/write | Size of gap printed between sheets. Only valid when SheetsPerPage = igMultipleSheets. |
| `DisplaySheetBoundary` | `Boolean` | read/write | Sheet boundary will be printed. Only valid when SheetsPerPage = igMultipleSheets. |
| `DisplayCutLine` | `Boolean` | read/write | Cut line will be printed in middle of gap. Only valid when SheetsPerPage = igMultipleSheets. |
| `UsePrinterMargins` | `Boolean` | read/write | Use the printer's default margins. Only valid when SheetsPerPage = igMultipleSheets. |
| `Orientation` | [DraftPrintOrientationConstants](enums.md#draftprintorientationconstants) | read/write | Orientation of print output - portrait or landscape. When SheetsPerPage = igSingleSheets, Orientation is only valid when AutoOrient = false. |
| `PaperWidth` | `Double` | read/write | Width of paper selected for printing |
| `PaperHeight` | `Double` | read/write | Height of paper selected for printing |
| `PaperSize` | [DraftPrintPaperSizeConstants](enums.md#draftprintpapersizeconstants) | read/write | Size of paper selected for printing. Not all sizes are supported on all printers. |
| `Copies` | `Short` | read/write | Number of copies to be printed |
| `IncludeWatermark` | `Boolean` | read/write | Watermark will be included |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddFile(FileName As String)` | `void` | Adds all of the file's working sheets to list of sheets to be printed. |
| `AddDocument(pDocument As DraftDocument*)` | `void` | Adds all of the file's working sheets to list of sheets to be printed. |
| `AddSheet(pSheet As Sheet*)` | `void` | Adds the working or background sheet to list of sheets to be printed. |
| `RemoveAllDocuments()` | `void` | Remove all documents from the list of files to be printed. |
| `GetMargins([out] pdLeft As Double*, [out] pdTop As Double*, [out] pdRight As Double*, [out] pdBottom As Double*)` | `void` | Margins for print. Margin is given in Units (igDraftPrintMillimeters or igDraftPrintInches). Only valid when SheetsPerPage = igMultipleSheets. |
| `SetMargins(dLeft As Double, dTop As Double, dRight As Double, dBottom As Double)` | `void` | Margins for print. Margin is given in Units (igDraftPrintMillimeters or igDraftPrintInches). Only valid when SheetsPerPage = igMultipleSheets. |
| `PrintOut()` | `void` | Prints sheets that have been added through AddDocument, AddFile, or AddSheet. List of sheets to be printed will be cleared after successful print. |
| `SavePreferences()` | `void` | Save print settings to preferences. |
| `GetOrigin([out] pdXOrigin As Double*, [out] pdYOrigin As Double*)` | `void` | Origin for print. Origin is given in Units (igDraftPrintMillimeters or igDraftPrintInches). Only valid when SheetsPerPage = igSingleSheet. |
| `SetOrigin(dXOrigin As Double, dYOrigin As Double)` | `void` | Origin for print. Origin is given in Units (igDraftPrintMillimeters or igDraftPrintInches). Only valid when SheetsPerPage = igSingleSheet. |
