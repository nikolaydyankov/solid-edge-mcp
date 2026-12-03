# SolidEdgeDraft — enums

## AssemblyDrawingViewTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly Drawing View Type Constants

| Name | Value | Description |
|---|---|---|
| seAssemblyDesignedView | 0 | Assembly Designed Drawing View Type - This is a view of an assembly with no simplification. |
| seAssemblySimplifiedView | 1 | Assembly Simplified Drawing View Type - This is a view of an assembly with simplification. All parts in the assembly that have simplification will be displayed as simplified. |
| seAssemblyConfigurationSimplifiedView | 2 | Assembly Configuration Simplified Drawing View Type - This is a view of an assembly with simplification. The display of the simplified parts will be based on the configuration. |

## BlockLabelOriginLocationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igBlockLabelTopLeft | 0 |  |
| igBlockLabelTopCenter | 1 |  |
| igBlockLabelTopRight | 2 |  |
| igBlockLabelMiddleLeft | 3 |  |
| igBlockLabelMiddleCenter | 4 |  |
| igBlockLabelMiddleRight | 5 |  |
| igBlockLabelBottomLeft | 6 |  |
| igBlockLabelBottomCenter | 7 |  |
| igBlockLabelBottomRight | 8 |  |
| igBlockLabelUnderLeft | 9 |  |
| igBlockLabelUnderCenter | 10 |  |
| igBlockLabelUnderRight | 11 |  |

## BlockTableType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igBlockOnlyList | 0 |  |
| igBlockViewList | 1 |  |

## BreakLinePairDirConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Orientation of break line pair

| Name | Value | Description |
|---|---|---|
| igBreakLinePairDirConstants_Vertical | 0 | Oriented vertically |
| igBreakLinePairDirConstants_Horizontal | 1 | Oriented horizontally |

## BreakLinePairOrientConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Orientation of break line pair

| Name | Value | Description |
|---|---|---|
| igBreakLinePairOrientConstants_Default | 0 | Default orientation |
| igBreakLinePairOrientConstants_Explicit | 1 | Explicit orientation |

## BreakLinePairTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Style of break line pair.

| Name | Value | Description |
|---|---|---|
| igBreakLinePairTypeConstants_Straight | 0 |  |
| igBreakLinePairTypeConstants_Cylindrical | 1 |  |
| igBreakLinePairTypeConstants_ShortBreak | 2 |  |
| igBreakLinePairTypeConstants_LongBreak | 3 |  |
| igBreakLinePairTypeConstants_ShortCurvedBreak | 4 |  |

## CleanProfileOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

The options available for cleaning profiles.

| Name | Value | Description |
|---|---|---|
| igCleanProfileDelete | 1 | Delete cleaned geometries. |
| igCleanProfileMove | 2 | Move cleaned geometries to an existing layer. |

## CollectDataFlag

*enum* · `{00000000-0000-0000-0000-000000000000}`

Collect training data of Draft

| Name | Value | Description |
|---|---|---|
| PartData | 0 |  |
| SheetSizeData | 1 |  |
| DrawingViewScaleData | 2 |  |
| OrthogonalViewData | 4 |  |
| IsoMetricViewData | 8 |  |
| BrokenviewData | 16 |  |
| SectionviewData | 32 |  |
| ExtractAllData | 63 |  |

## CoordinateSystem2dAxisConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Coordinate Systems 2d Axis Constants

| Name | Value | Description |
|---|---|---|
| seCoordinateSystem2dAxisLow | 0 | Coordinate Systems 2d Axis Constants - Low |
| seCoordinateSystem2dAxisHigh | 1 | Coordinate Systems 2d Axis Constants - High |

## DVThreadDisplayModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Specifies drawing view thread display preference

| Name | Value | Description |
|---|---|---|
| seDVThreadDisplayModeANSI | 0 | ANSI Thread display |
| seDVThreadDisplayModeISO | 1 | ISO Thread display |
| seDVThreadDisplayModeJIS | 2 | JIS Thread display |
| seDVThreadDisplayModeJISISO | 3 | JIS - ISO Thread display |
| seDVThreadDisplayModeESKD | 4 | ESKD Thread display |

## DetailEnvelopeStandardConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Enumerates the standards used to display the detail envelope.

| Name | Value | Description |
|---|---|---|
| seDetailEnvelopeANSI | 0 | The ANSI standard, the caption is embedded within the detail envelope. |
| seDetailEnvelopeISO | 1 | The ISO standard, the caption is displayed below the detail envelope. |
| seDetailEnvelopeESKD | 2 | The ESKD standard, the caption is displayed below the detail envelope. A leader line connects the caption to the detail envelope. |

## DimWeldBeadWeldImportConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weld Bead Weld Imports

| Name | Value | Description |
|---|---|---|
| igDimWeldBeadWeldImportUnknown | 0 | Weld Bead Weld Import - Unknown |
| igDimWeldBeadWeldImportLocal | 1 | Weld Bead Weld Import - Local |
| igDimWeldBeadWeldImportImported | 2 | Weld Bead Weld Import - Imported |

## DimWeldBeadWeldStandardConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weld Bead Weld Standards

| Name | Value | Description |
|---|---|---|
| igDimWeldBeadWeldStandardUnknown | 0 | Weld Bead Weld Standard - Unknown |
| igDimWeldBeadWeldStandardANSI | 1 | Weld Bead Weld Standard - ANSI |
| igDimWeldBeadWeldStandardISO | 2 | Weld Bead Weld Standard - ISO |
| igDimWeldBeadWeldStandardDIN | 3 | Weld Bead Weld Standard - DIN |

## DimWeldBeadWeldTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weld Bead Weld Types

| Name | Value | Description |
|---|---|---|
| igDimWeldBeadWeldTypeUnknown | 0 | Weld Bead Weld Type - Unknown |
| igDimWeldBeadWeldTypeContinuous | 1 | Weld Bead Weld Type - Continuous |
| igDimWeldBeadWeldTypeStitch | 2 | Weld Bead Weld Type - Stitch |

## DimWeldBeadWeldmentShapeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weld Bead Weldment Shapes

| Name | Value | Description |
|---|---|---|
| igDimWeldBeadWeldmentShapeUnknown | 0 | Weld Bead Weldment Shape - Unknown |
| igDimWeldBeadWeldmentShapeFill | 1 | Weld Bead Weldment Shape - Fill |
| igDimWeldBeadWeldmentShapeConcave | 2 | Weld Bead Weldment Shape - Concave |
| igDimWeldBeadWeldmentShapeConvex | 3 | Weld Bead Weldment Shape - Convex |

## DimWeldBeadWeldmentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weld Bead Weldment Types

| Name | Value | Description |
|---|---|---|
| igDimWeldBeadWeldmentTypeUnknown | 0 | Weld Bead Weldment Type - Unknown |
| igDimWeldBeadWeldmentTypeFillet | 1 | Weld Bead Weldment Type - Fillet |
| igDimWeldBeadWeldmentTypeFill | 2 | Weld Bead Weldment Type - Fill |
| igDimWeldBeadWeldmentTypeLabel | 3 | Weld Bead Weldment Type - Label |

## DimWeldLabelImportConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igDimWeldLabelImportUnknown | 0 |  |
| igDimWeldLabelLocal | 1 |  |
| igDimWeldLabelImported | 2 |  |

## DimensionTrackerReasonCode

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igDTRC_Unknown | 0 |  |
| igDTRC_ValueChanged | 1 |  |
| igDTRC_TerminatorMoved | 2 |  |
| igDTRC_DetachedRebindFailure | 3 |  |
| igDTRC_DetachedNoEdgeInformation | 4 |  |
| igDTRC_Deleted | 5 |  |
| igDTRC_ReattachedToAvailableGeometry | 6 |  |
| igDTRC_ContentChanged | 7 |  |
| igDTRC_DetachedAxisRebindFailure | 8 |  |
| igDTRC_DetachedFromBlockTable | 9 |  |

## DraftGlobalConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Draft Global Constants

| Name | Value | Description |
|---|---|---|
| seDraftSelectToolWireFrameFilter | 1 | Select Tool - Wireframe filter |
| seDraftSelectToolRelationHandleFilter | 2 | Select Tool - Relation Handle filter |
| seDraftSelectToolDimensionAnnotationFilter | 3 | Select Tool - Dimension Annotation filter |
| seDraftSelectToolTextFilter | 4 | Select Tool - Text filter |
| seDraftSelectToolDrawingViewFilter | 5 | Select Tool - Drawing View filter |
| seDraftSelectToolActiveLayerFilter | 6 | Select Tool - Active Layer filter |
| seDraftTableShowPropertyText | 7 | Gets or Sets ShowPropertyText Option |

## DraftPrintOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Orientation of print output - portrait or landscape.

| Name | Value | Description |
|---|---|---|
| igDraftPrintPortrait | 0 | Portrait |
| igDraftPrintLandscape | 1 | Landscape |

## DraftPrintPaperSizeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Common printer paper sizes

| Name | Value | Description |
|---|---|---|
| igDraftPrintPaperSize_Custom | 0 | Custom paper size. Size is defined by PaperWidth and PaperHeight. |
| igDraftPrintPaperSize_LETTER | 1 | Letter, 8 1/2- by 11-inches |
| igDraftPrintPaperSize_LETTERSMALL | 2 | Letter Small, 8 1/2- by 11-inches |
| igDraftPrintPaperSize_TABLOID | 3 | Tabloid, 11- by 17-inches |
| igDraftPrintPaperSize_LEDGER | 4 | Ledger, 17- by 11-inches |
| igDraftPrintPaperSize_LEGAL | 5 | Legal, 8 1/2- by 14-inches |
| igDraftPrintPaperSize_STATEMENT | 6 | Statement, 5 1/2- by 8 1/2-inches |
| igDraftPrintPaperSize_EXECUTIVE | 7 | Executive, 7 1/4- by 10 1/2-inches |
| igDraftPrintPaperSize_A3 | 8 | A3 sheet, 297- by 420-millimeters |
| igDraftPrintPaperSize_A4 | 9 | A4 sheet, 210- by 297-millimeters |
| igDraftPrintPaperSize_A4SMALL | 10 | A4 small sheet, 210- by 297-millimeters |
| igDraftPrintPaperSize_A5 | 11 | A5 sheet, 148- by 210-millimeters |
| igDraftPrintPaperSize_B4 | 12 | B4 sheet, 250- by 354-millimeters |
| igDraftPrintPaperSize_B5 | 13 | B5 sheet, 182- by 257-millimeter paper |
| igDraftPrintPaperSize_FOLIO | 14 | Folio, 8 1/2- by 13-inch paper |
| igDraftPrintPaperSize_QUARTO | 15 | Quarto, 215- by 275-millimeter paper |
| igDraftPrintPaperSize_10X14 | 16 | 10- by 11-inch sheet |
| igDraftPrintPaperSize_11X17 | 17 | 11- by 17-inch sheet |
| igDraftPrintPaperSize_NOTE | 18 | Note, 8 1/2- by 11-inches |
| igDraftPrintPaperSize_ENV_9 | 19 | #9 Envelope, 3 7/8- by 8 7/8-inches |
| igDraftPrintPaperSize_ENV_10 | 20 | #10 Envelope, 4 1/8- by 9 1/2-inches |
| igDraftPrintPaperSize_ENV_11 | 21 | #11 Envelope, 4 1/2- by 10 3/8-inches |
| igDraftPrintPaperSize_ENV_12 | 22 | #12 Envelope, 4 3/4- by 11-inches |
| igDraftPrintPaperSize_ENV_14 | 23 | #14 Envelope, 5- by 11 1/2-inches |
| igDraftPrintPaperSize_CSHEET | 24 | C Sheet, 17- by 22-inches |
| igDraftPrintPaperSize_DSHEET | 25 | D Sheet, 22- by 34-inches |
| igDraftPrintPaperSize_ESHEET | 26 | E Sheet, 34- by 44-inches |
| igDraftPrintPaperSize_ENV_DL | 27 | DL Envelope, 110- by 220-millimeters |
| igDraftPrintPaperSize_ENV_C5 | 28 | C5 Envelope, 162- by 229-millimeters |
| igDraftPrintPaperSize_ENV_C3 | 29 | C3 Envelope, 324- by 458-millimeters |
| igDraftPrintPaperSize_ENV_C4 | 30 | C4 Envelope, 229- by 324-millimeters |
| igDraftPrintPaperSize_ENV_C6 | 31 | C6 Envelope, 114- by 162-millimeters |
| igDraftPrintPaperSize_ENV_C65 | 32 | C65 Envelope, 114- by 229-millimeters |
| igDraftPrintPaperSize_ENV_B4 | 33 | B4 Envelope, 250- by 353-millimeters |
| igDraftPrintPaperSize_ENV_B5 | 34 | B5 Envelope, 176- by 250-millimeters |
| igDraftPrintPaperSize_ENV_B6 | 35 | B6 Envelope, 176- by 125-millimeters |
| igDraftPrintPaperSize_ENV_ITALY | 36 | Italy Envelope, 110- by 230-millimeters |
| igDraftPrintPaperSize_ENV_MONARCH | 37 | Monarch Envelope, 3 7/8- by 7 1/2-inches |
| igDraftPrintPaperSize_ENV_PERSONAL | 38 | 6 3/4 Envelope, 3 5/8- by 6 1/2-inches |
| igDraftPrintPaperSize_FANFOLD_US | 39 | US Std Fanfold, 14 7/8- by 11-inches |
| igDraftPrintPaperSize_FANFOLD_STD_GERMAN | 40 | German Std Fanfold, 8 1/2- by 12-inches |
| igDraftPrintPaperSize_FANFOLD_LGL_GERMAN | 41 | German Legal Fanfold, 8 - by 13-inches |
| igDraftPrintPaperSize_ISO_B4 | 42 | B4 (ISO) 250- by 353-millimeters paper |
| igDraftPrintPaperSize_JAPANESE_POSTCARD | 43 | Japanese Postcard, 100- by 148-millimeters |
| igDraftPrintPaperSize_9X11 | 44 | 9- by 11-inch sheet |
| igDraftPrintPaperSize_10X11 | 45 | 10- by 11-inch sheet |
| igDraftPrintPaperSize_15X11 | 46 | 15- by 11-inch sheet |
| igDraftPrintPaperSize_ENV_INVITE | 47 | Envelope Invite 220 x 220 mm |
| igDraftPrintPaperSize_LETTER_EXTRA | 50 | Letter Extra 9 1/2 x 12 inches |
| igDraftPrintPaperSize_LEGAL_EXTRA | 51 | Legal Extra 9 1/2 x 15 inches |
| igDraftPrintPaperSize_TABLOID_EXTRA | 52 | Tabloid, 11.69 x 18-inches |
| igDraftPrintPaperSize_A4_EXTRA | 53 | A4 sheet, 9.27 x 12.69 inches |
| igDraftPrintPaperSize_LETTER_TRANSVERSE | 54 | Letter Transverse 8 1/2 x 11-inches |
| igDraftPrintPaperSize_A4_TRANSVERSE | 55 | A4 Transverse 210 x 297 millimeters |
| igDraftPrintPaperSize_LETTER_EXTRA_TRANSVERSE | 56 | Letter Extra Transverse 9 1/2 x 12 inches |
| igDraftPrintPaperSize_A_PLUS | 57 | SuperA/A4 227 x 356 -millimeters |
| igDraftPrintPaperSize_B_PLUS | 58 | SuperB/A3 305 x 487-millimeters |
| igDraftPrintPaperSize_A4_PLUS | 60 | A4 Plus 210 x 330-millimeters |
| igDraftPrintPaperSize_A5_TRANSVERSE | 61 | A5 Transverse 148 x 210-millimeters |
| igDraftPrintPaperSize_A3_EXTRA | 63 | A3 Extra 322 x 445-millimeters |
| igDraftPrintPaperSize_A5_EXTRA | 64 | A5 Extra 174 x 235-millimeters |
| igDraftPrintPaperSize_B5_EXTRA | 65 | B5 (ISO) Extra 201 x 276-millimeters |
| igDraftPrintPaperSize_A2 | 66 | A2 sheet, 420 x 594-millimeters |
| igDraftPrintPaperSize_A3_TRANSVERSE | 67 | A3 Transverse 297 x 420-millimeters |
| igDraftPrintPaperSize_A3_EXTRA_TRANSVERSE | 68 | A3 Extra Transverse 322 x 445-millimeters |
| igDraftPrintPaperSize_DBL_JAPANESE_POSTCARD | 69 | Double Japanese Postcard, 200- by 148-millimeters |
| igDraftPrintPaperSize_A6 | 70 | A6 sheet, 105- by 148-millimeters |
| igDraftPrintPaperSize_JENV_KAKU2 | 71 | Japanese Envelope Kaku #2 |
| igDraftPrintPaperSize_JENV_KAKU3 | 72 | Japanese Envelope Kaku #3 |
| igDraftPrintPaperSize_CHOU3 | 73 | Japanese Envelope Chou #3 |
| igDraftPrintPaperSize_CHOU4 | 74 | Japanese Envelope Chou #4 |
| igDraftPrintPaperSize_LETTER_ROTATED | 75 | Letter Rotated 11 by 8 1/2 inches |
| igDraftPrintPaperSize_A3_ROTATED | 76 | A3 rotated sheet, 420- by 297-millimeters |
| igDraftPrintPaperSize_A4_ROTATED | 77 | A4 rotated sheet, 297- by 210-millimeters |
| igDraftPrintPaperSize_A5_ROTATED | 78 | A5 rotated sheet, 210- by 148-millimeters |
| igDraftPrintPaperSize_B4_JIS_ROTATED | 79 | B4 (JIS) rotated sheet, 364- by 257-millimeters |
| igDraftPrintPaperSize_B5_JIS_ROTATED | 80 | B5 (JIS) rotated sheet, 257- by 182-millimeters |
| igDraftPrintPaperSize_JAPANESE_POSTCARD_ROTATED | 81 | Japanese Postcard Rotated, 148- by 100-millimeters |
| igDraftPrintPaperSize_DBL_JAPANESE_POSTCARD_ROTATED | 82 | Double Japanese Postcard Rotated, 148- by 200-millimeters |
| igDraftPrintPaperSize_A6_ROTATED | 83 | A6 rotated sheet, 148- by 105-millimeters |
| igDraftPrintPaperSize_JENV_KAKU2_ROTATED | 84 | Japanese Envelope Kaku #2 Rotated |
| igDraftPrintPaperSize_JENV_KAKU3_ROTATED | 85 | Japanese Envelope Kaku #3 Rotated |
| igDraftPrintPaperSize_CHOU3_ROTATED | 86 | Japanese Envelope Chou #3 Rotated |
| igDraftPrintPaperSize_CHOU4_ROTATED | 87 | Japanese Envelope Chou #4 Rotated |
| igDraftPrintPaperSize_B6_JIS | 88 | B6 (JIS) sheet, 128- by 182-millimeters |
| igDraftPrintPaperSize_B6_JIS_ROTATED | 89 | B6 (JIS) rotated sheet, 182- by 128-millimeters |
| igDraftPrintPaperSize_12X11 | 90 | 12- by 11-inch sheet |
| igDraftPrintPaperSize_JENV_YOU4 | 91 | Japanese Envelope You #4 |
| igDraftPrintPaperSize_JENV_YOU4_ROTATED | 92 | Japanese Envelope You #4 Rotated |
| igDraftPrintPaperSize_P16K | 93 | PRC 16K, 146- by 215-millimeters |
| igDraftPrintPaperSize_P32K | 94 | PRC 32K, 97- by 151-millimeters |
| igDraftPrintPaperSize_P32KBIG | 95 | PRC 32K(Big) 97- by 151-millimeters |
| igDraftPrintPaperSize_PENV_1 | 96 | PRC Envelope #1, 102- by 165-millimeters |
| igDraftPrintPaperSize_PENV_2 | 97 | PRC Envelope #2, 102- by 176-millimeters |
| igDraftPrintPaperSize_PENV_3 | 98 | PRC Envelope #3, 125- by 176-millimeters |
| igDraftPrintPaperSize_PENV_4 | 99 | PRC Envelope #4, 110- by 208-millimeters |
| igDraftPrintPaperSize_PENV_5 | 100 | PRC Envelope #5, 110- by 220-millimeters |
| igDraftPrintPaperSize_PENV_6 | 101 | PRC Envelope #6, 120- by 230-millimeters |
| igDraftPrintPaperSize_PENV_7 | 102 | PRC Envelope #7, 160- by 230-millimeters |
| igDraftPrintPaperSize_PENV_8 | 103 | PRC Envelope #8, 120- by 309-millimeters |
| igDraftPrintPaperSize_PENV_9 | 104 | PRC Envelope #9, 229- by 324-millimeters |
| igDraftPrintPaperSize_PENV_10 | 105 | PRC Envelope #10, 324- by 458-millimeters |
| igDraftPrintPaperSize_P16K_ROTATED | 106 | PRC 16K Rotated, 215- by 146-millimeters |
| igDraftPrintPaperSize_P32K_ROTATED | 107 | PRC 32K Rotated, 151- by 97-millimeters |
| igDraftPrintPaperSize_P32KBIG_ROTATED | 108 | PRC 32K(Big) Rotated, 151- by 97-millimeters |
| igDraftPrintPaperSize_PENV_1_ROTATED | 109 | PRC Envelope #1 Rotated, 165- by 102-millimeters |
| igDraftPrintPaperSize_PENV_2_ROTATED | 110 | PRC Envelope #2 Rotated, 176- by 102-millimeters |
| igDraftPrintPaperSize_PENV_3_ROTATED | 111 | PRC Envelope #3 Rotated, 176- by 125-millimeters |
| igDraftPrintPaperSize_PENV_4_ROTATED | 112 | PRC Envelope #4 Rotated, 208- by 110-millimeters |
| igDraftPrintPaperSize_PENV_5_ROTATED | 113 | PRC Envelope #5 Rotated, 220- by 110-millimeters |
| igDraftPrintPaperSize_PENV_6_ROTATED | 114 | PRC Envelope #6 Rotated, 230- by 120-millimeters |
| igDraftPrintPaperSize_PENV_7_ROTATED | 115 | PRC Envelope #7 Rotated, 230- by 160-millimeters |
| igDraftPrintPaperSize_PENV_8_ROTATED | 116 | PRC Envelope #8 Rotated, 309- by 120-millimeters |
| igDraftPrintPaperSize_PENV_9_ROTATED | 117 | PRC Envelope #9 Rotated, 324- by 229-millimeters |
| igDraftPrintPaperSize_PENV_10_ROTATED | 118 | PRC Envelope #10 Rotated, 458- by 324-millimeters |

## DraftPrintScaleTooLargeActionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Defines what action will be taken when printing a sheet that will not fit on the selected paper size.

| Name | Value | Description |
|---|---|---|
| igDraftPrintScaleToFit | 0 | If the sheet is too large to print on the selected paper size at the selected scale, the scale will be adjusted to make the sheet fit. |
| igDraftSkipDocument | 1 | If the sheet is too large to print on the selected paper size at the selected scale, all sheets for that document will be skipped. |

## DraftPrintSheetsPerPageConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Number of sheets to be printed per page.

| Name | Value | Description |
|---|---|---|
| igSingleSheet | 0 | Print a single sheet per page. |
| igMultipleSheets | 1 | Print multiple sheets per page. |

## DraftPrintUnitsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Units for Draft Print Utility options.

| Name | Value | Description |
|---|---|---|
| igDraftPrintMillimeters | 0 | Millimeters |
| igDraftPrintInches | 1 | Inches |

## DraftSectionViewType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seDraftSectionViewTypeStandard | 0 |  |
| seDraftSectionViewTypeRevolved | 1 |  |

## DrawingViewBsplineSimplificationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

DrawingView Bspline Simplification Constants

| Name | Value | Description |
|---|---|---|
| igAlwaysSimplify | 0 | DrawingView Bspline Simplification Constants - Always Simplify Bsplines |
| igSimplifyNonPlanarOnly | 1 | DrawingView Bspline Simplification Constants - Only Simplify Non-Planar Bsplines |
| igNeverSimplify | 2 | DrawingView Bspline Simplification Constants - Never Simplify Bsplines |

## DrawingViewDefaultsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Specifies the defaults for drawing view creation using AddEmptyView.

| Name | Value | Description |
|---|---|---|
| seDrawingViewDefaultsPrincipal | 0 | Specifies the defaults for drawing view creation using AddEmptyView. |
| seDrawingViewDefaultsPictorial | 1 | Specifies the defaults for drawing view creation using AddEmptyView. |

## DrawingViewEdgeStyleMappingEdgeType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drawing view edge type used to get or set its edge style

| Name | Value | Description |
|---|---|---|
| seDVEdgeStyleMapping_VisibleEdge | 0 |  |
| seDVEdgeStyleMapping_HiddenEdge | 1 |  |
| seDVEdgeStyleMapping_TangentEdge | 2 |  |
| seDVEdgeStyleMapping_CoordinateSystemEdge | 3 |  |
| seDVEdgeStyleMapping_ReferenceVisibleEdge | 4 |  |
| seDVEdgeStyleMapping_ReferenceHiddenEdge | 5 |  |
| seDVEdgeStyleMapping_ReferenceTangentEdge | 6 |  |

## DrawingViewIntersectionProcessingConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

DrawingView Intersection Processing Constants

| Name | Value | Description |
|---|---|---|
| igNoIntersectionProcessing | 0 | DrawingView Intersection Processing Constants - No Intersection Processing |
| igNoInterferenceEdges | 1 | DrawingView Intersection Processing Constants - No Interference Edges |
| igInterferenceEdgesThreadedPartsOnly | 2 | DrawingView Intersection Processing Constants - Interference Edges for Threaded Parts Only |
| igInterferenceEdgesAllParts | 3 | DrawingView Intersection Processing Constants - Interference Edges for All Parts |

## DrawingViewProjectionAngleConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Specifies first or third angle projection drawing view preference

| Name | Value | Description |
|---|---|---|
| ProjectionAngleFirst | 0 | First angle projection |
| ProjectionAngleThird | 1 | Third angle projection |

## DrawingViewShadingQualityConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igShadingQualityLevel1 | 1 |  |
| igShadingQualityLevel2 | 2 |  |
| igShadingQualityLevel3 | 3 |  |
| igShadingQualityLevel4 | 4 |  |

## DrawingViewSimplifiedAssemblyOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Specifies how simplified assemblies will be used in the drawing view.

| Name | Value | Description |
|---|---|---|
| seDrawingViewSimplifiedAssemblyOptionNone | 0 |  |
| seDrawingViewSimplifiedAssemblyOptionAllSubassemblies | 1 |  |
| seDrawingViewSimplifiedAssemblyOptionByConfiguration | 2 |  |
| seDrawingViewSimplifiedAssemblyOptionTopAssembly | 3 |  |

## DrawingViewSimplifiedPartOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Specifies how simplified parts will be used in the drawing view.

| Name | Value | Description |
|---|---|---|
| seDrawingViewSimplifiedPartOptionNone | 0 |  |
| seDrawingViewSimplifiedPartOptionAllParts | 1 |  |
| seDrawingViewSimplifiedPartOptionByConfiguration | 2 |  |

## DrawingViewSnapShotQualityConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

DrawingView SnapShot/Draft Quality Constants

| Name | Value | Description |
|---|---|---|
| igViewIsNotSnapShot | -1 | DrawingView SnapShot/Draft Quality Constants - NOT A SNAPSHOT/DRAFT QUALITY VIEW |
| igSnapShotQualityLevel1 | 1 | DrawingView SnapShot/Draft Quality Constants - Level 1 |
| igSnapShotQualityLevel2 | 2 | DrawingView SnapShot/Draft Quality Constants - Level 2 |
| igSnapShotQualityLevel3 | 3 | DrawingView SnapShot/Draft Quality Constants - Level 3 |
| igSnapShotQualityLevel4 | 4 | DrawingView SnapShot/Draft Quality Constants - Level 4 (OBSOLETE in Solid Edge/Draft v17) |
| igSnapShotQualityLevel5 | 5 | DrawingView SnapShot/Draft Quality Constants - Level 5 (OBSOLETE in Solid Edge/Draft v17) |

## DrawingViewStyleMappingElementType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drawing view type used to get or set the style name to use when creating drawing views of the specified type.

| Name | Value | Description |
|---|---|---|
| seDVStyleMapping_PrincipalAndPictorialViews | 0 |  |
| seDVStyleMapping_2DmodelViews | 1 |  |
| seDVStyleMapping_SectionViews | 2 |  |
| seDVStyleMapping_AuxiliaryViews | 3 |  |
| seDVStyleMapping_DetailViews | 4 |  |
| seDVStyleMapping_CuttingPlane | 5 |  |
| seDVStyleMapping_ViewingPlane | 6 |  |
| seDVStyleMapping_DetailEnvelope | 7 |  |
| seDVStyleMapping_NailboardView | 8 |  |
| seDVStyleMapping_ConnectorView | 9 |  |

## DrawingViewTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drawing View Type Constants

| Name | Value | Description |
|---|---|---|
| igNullView | 0 | Drawing View Type - Null View |
| igPrincipleView | 1 | Drawing View Type - Principle View |
| igIsometricView | 2 | Drawing View Type - Isometric View |
| igAuxiliaryView | 3 | Drawing View Type - Auxiliary View |
| igXSectionView | 4 | Drawing View Type - Cross-Section View |
| igDetailView | 5 | Drawing View Type - Detail View |
| igIsoXSectionView | 6 | Drawing View Type - Isometric Cross-Section View |
| igUserView | 7 | Drawing View Type - User-Defined View |
| igRevolvedSectionView | 8 | Drawing View Type - Revolved Section View |
| igBrokenView | 9 | Drawing View Type - Broken View |
| igNailboardView | 10 | Drawing View Type - User-Defined View |

## DrawingViewVHL_ToleranceOverrideQualityConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

DrawingView VHL Tolerance Constants

| Name | Value | Description |
|---|---|---|
| igViewNotVHL | -1 | DrawingView VHL Tolerance Constants - NOT A HIGH-QUALITY VIEW |
| igVHL_Tolerance_Use_SE_Default | 0 | DrawingView VHL Tolerance Constants - Using Solid Edge Default VHL Tolerance |
| igVHL_ToleranceOverrideQualityLevel1 | 1 | DrawingView VHL Tolerance Constants - Quality Level 1 |
| igVHL_ToleranceOverrideQualityLevel2 | 2 | DrawingView VHL Tolerance Constants - Quality Level 2 |
| igVHL_ToleranceOverrideQualityLevel3 | 3 | DrawingView VHL Tolerance Constants - Quality Level 3 |
| igVHL_ToleranceOverrideQualityLevel4 | 4 | DrawingView VHL Tolerance Constants - Quality Level 4 |
| igVHL_ToleranceOverrideQualityLevel5 | 5 | DrawingView VHL Tolerance Constants - Quality Level 5 |

## FoldTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Fold Type Constants

| Name | Value | Description |
|---|---|---|
| igNullFold | 0 | Fold Type - Null Fold |
| igFoldUp | 1 | Fold Type - Fold Up |
| igFoldDown | 2 | Fold Type - Fold Down |
| igFoldRight | 3 | Fold Type - Fold Right |
| igFoldLeft | 4 | Fold Type - Fold Left |
| igFoldUpRight | 5 | Fold Type - Fold Up Right |
| igFoldUpLeft | 6 | Fold Type - Fold Up Left |
| igFoldDownRight | 7 | Fold Type - Fold Down Right |
| igFoldDownLeft | 8 | Fold Type - Fold Down Left |

## GraphicMemberEdgeTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

GraphicMember Edge Type Constants

| Name | Value | Description |
|---|---|---|
| seUnknownEdgeType | 0 | GraphicMember Edge Type Constants - Unknown |
| seModelEdgeType | 1 | GraphicMember Edge Type Constants - Model |
| seSilhouetteEdgeType | 2 | GraphicMember Edge Type Constants - Silhouette |
| seSectionEdgeType | 3 | GraphicMember Edge Type Constants - Section View |
| seSnapshotEdgeType | 4 | GraphicMember Edge Type Constants - Snapshot View |
| seThreadEdgeType | 5 | GraphicMember Edge Type Constants - Thread |
| seBendCenterlineEdgeType | 6 | GraphicMember Edge Type Constants - Bend Centerline |
| seCoordinateSystemType | 7 | GraphicMember Edge Type Constants - Coordinate System |

## GridDisplayOptionsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Options for displaying the grid.

| Name | Value | Description |
|---|---|---|
| igGridDisplayedAsLines | 0 | Display grid as lines. |
| igGridDisplayedAsPoints | 1 | Display grid as points. |

## GridSnapOptionsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Options for snapping to the grid.

| Name | Value | Description |
|---|---|---|
| igGridSnapUsingLines | 0 | Snap to grid lines. |
| igGridSnapUsingPoints | 1 | Snap to grid points. |

## GussetPlateNamingFormat

*enum* · `{00000000-0000-0000-0000-000000000000}`

Gusset Plate Naming Representation Type

| Name | Value | Description |
|---|---|---|
| igNamingFormatParameter | 0 | Gusset Plate Naming Representation: Parameters |
| igNamingFormatThickness | 1 | Gusset Plate Naming Representation: Thickness |
| igNamingFormatMaterial | 2 | Gusset Plate Naming Representation: Material |
| igNamingFormatNumber | 3 | Gusset Plate Naming Representation: Number |
| igNamingFormatNone | 4 | Gusset Plate Naming Representation: None |

## GussetPlateUniquenessCriteria

*enum* · `{00000000-0000-0000-0000-000000000000}`

Gusset Plate Uniqueness Criteria Type

| Name | Value | Description |
|---|---|---|
| igUniquenessCriteriaGussetParameter | 0 | Gusset Plate Uniqueness Criteria: Gusset Parameters |
| igUniquenessCriteriaCuttingStock | 1 | Gusset Plate Uniqueness Criteria: Cutting Stock |

## HTHoleTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seHTOther | 0 |  |
| seHTSimple | 1 |  |
| seHTCounterbore | 2 |  |
| seHTCountersink | 3 |  |
| seHTSimpleThreaded | 4 |  |
| seHTCounterboreThreaded | 5 |  |
| seHTCountersinkThreaded | 6 |  |
| seHTCounterdrill | 7 |  |
| seHTCounterdrillThreaded | 8 |  |

## HoleTable2AngularUnit

*enum* · `{00000000-0000-0000-0000-000000000000}`

Hole Table2 Angular Units

| Name | Value | Description |
|---|---|---|
| igHoleTable2AngularDegrees | 0 | Degrees |
| igHoleTable2AngularDegMinSec | 1 | Deg-Min-Sec |
| igHoleTable2AngularRadians | 2 | Radians |

## HoleTable2DMSRoundOffTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Hole Table2 Angle Degree-Minute-Sec Round off

| Name | Value | Description |
|---|---|---|
| igHoleTable2Angular10Degree | 1 | Degree-Minute-Sec Round off 10 Degree |
| igHoleTable2Angular1Degree | 2 | Degree-Minute-Sec Round off 1 Degree |
| igHoleTable2Angular10Minute | 3 | Degree-Minute-Sec Round off 10 Minute |
| igHoleTable2Angular1Minute | 4 | Degree-Minute-Sec Round off 1 Minute |
| igHoleTable2Angular10Second | 5 | Degree-Minute-Sec Round off 10 Second |
| igHoleTable2Angular1Second | 6 | Degree-Minute-Sec Round off 1 Second |

## HoleTable2DecimalRoundOffTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Hole Table2 Decimal Round off

| Name | Value | Description |
|---|---|---|
| igHoleTable2Decimal1 | 0 | Decimal Round off 1 |
| igHoleTable2Decimal_1 | 1 | Decimal Round off .1 |
| igHoleTable2Decimal_2 | 2 | Decimal Round off .12 |
| igHoleTable2Decimal_3 | 3 | Decimal Round off .123 |
| igHoleTable2Decimal_4 | 4 | Decimal Round off .1234 |
| igHoleTable2Decimal_5 | 5 | Decimal Round off .12345 |
| igHoleTable2Decimal_6 | 6 | Decimal Round off .123456 |
| igHoleTable2Decimal_7 | 7 | Decimal Round off .1234567 |

## HoleTable2PrimaryLinearUnit

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igHoleTable2LinearMM | 0 |  |
| igHoleTable2LinearInches | 1 |  |

## HoleTableAnnotPosition

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igAnnotPosTopLeft | 0 |  |
| igAnnotPosTopRight | 1 |  |
| igAnnotPosBottomLeft | 2 |  |
| igAnnotPosBottomRight | 3 |  |

## HoleTableCalloutType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igHoleCallout1 | 1 |  |
| igHoleCallout2 | 2 |  |
| igHoleCallout3 | 3 |  |
| igHoleCallout4 | 4 |  |

## HoleTableDelimiterType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igDelimiterTypeNone | 0 |  |
| igDelimiterTypeDot | 1 |  |
| igDelimiterTypeComma | 2 |  |
| igDelimiterTypeSpace | 3 |  |

## HoleTableType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igByDrawingView | 0 |  |
| igByUserSelection | 1 |  |
| igByFeature | 2 |  |

## KeypointIndexConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

KeyPoint Index Constants

| Name | Value | Description |
|---|---|---|
| igArcCenter | 0 |  |
| igArcStart | 1 |  |
| igArcEnd | 2 |  |
| igArcMiddle | 3 |  |
| igArcBottomSilhouettePoint | 4 |  |
| igArcTopSilhouettePoint | 5 |  |
| igArcLeftSilhouettePoint | 6 |  |
| igArcRightSilhouettePoint | 7 |  |
| igCircleCenter | 0 |  |
| igCircleMajorAxis | 1 |  |
| igCircleBottomSilhouettePoint | 2 |  |
| igCircleTopSilhouettePoint | 3 |  |
| igCircleLeftSilhouettePoint | 4 |  |
| igCircleRightSilhouettePoint | 5 |  |
| igEllipseArcCenter | 0 |  |
| igEllipseArcStart | 1 |  |
| igEllipseArcEnd | 2 |  |
| igEllipseArcMajor | 4 |  |
| igEllipseArcMinor | 5 |  |
| igEllipseArcBottomSilhouettePoint | 6 |  |
| igEllipseArcTopSilhouettePoint | 7 |  |
| igEllipseArcLeftSilhouettePoint | 8 |  |
| igEllipseArcRightSilhouettePoint | 9 |  |
| igEllipseArcMajorReverse | 10 |  |
| igEllipseArcMinorReverse | 11 |  |
| igEllipseCenter | 0 |  |
| igEllipseMajor | 1 |  |
| igEllipseMinor | 2 |  |
| igEllipseMajorReverse | 3 |  |
| igEllipseMinorReverse | 4 |  |
| igEllipseBottomSilhouettePoint | 6 |  |
| igEllipseTopSilhouettePoint | 7 |  |
| igEllipseLeftSilhouettePoint | 8 |  |
| igEllipseRightSilhouettePoint | 9 |  |
| igLineStart | 0 |  |
| igLineEnd | 1 |  |
| igLineMiddle | 2 |  |
| igBsplineCurveStart | 0 |  |
| igBsplineCurveEnd | 1 |  |

## LineupTextAlignOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Line up text alignment options

| Name | Value | Description |
|---|---|---|
| igAlignLeft | 0 | Line up text alignment option: Align Left |
| igAlignRight | 1 | Line up text alignment option: Align Right |
| igAlignCenter | 2 | Line up text alignment option: Align Center |
| igAlignBottom | 3 | Line up text alignment option: Align Bottom |
| igAlignTop | 4 | Line up text alignment option: Align Top |
| igAlignMiddle | 5 | Line up text alignment option: Align Middle |
| igAlignBreakLineHorizontal | 6 | Line up text alignment option: Align Horizontal |
| igAlignBreakLineVertical | 7 | Line up text alignment option: Align Vertical |

## ModelLinkTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

ModelLink Constants

| Name | Value | Description |
|---|---|---|
| igPartLink | 0 | ModelLink - Part Link |
| igAssemblyLink | 1 | ModelLink - Assembly Link |
| igWeldmentLink | 2 |  |

## ModelMemberComponentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

ModelMember Type Constants

| Name | Value | Description |
|---|---|---|
| seAssemblyMemberType | 0 | ModelMember Type Constants - Assembly |
| sePartMemberType | 1 | ModelMember Type Constants - Part |
| seConstructionMemberType | 2 | ModelMember Type Constants - Construction |
| seWeldmentMemberType | 3 | ModelMember Type Constants - Weldment |
| seWeldPartMemberType | 4 | ModelMember Type Constants - Welded Part |
| seWeldBeadMemberType | 5 | ModelMember Type Constants - Weld Bead |
| seSheetMetalMemberType | 6 | ModelMember Type Constants - Sheet Metal |
| seSolidBodyMemberType | 7 | ModelMember Type Constants - Solid Body |
| seReferencePlaneMemberType | 8 | ModelMember Type Constants - Reference Plane |
| seSketchMemberType | 9 | ModelMember Type Constants - Sketch |
| seTubeCenterlineMemberType | 10 | ModelMember Type Constants - Tube Centerline |
| seCoordinateSystemMemberType | 11 | ModelMember Type Constants - Coordinate System |

## ModelMemberDisplayTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

ModelMember Display Type Constants

| Name | Value | Description |
|---|---|---|
| seShowPart | 0 | ModelMember Display Type Constants - Show |
| seHidePart | 1 | ModelMember Display Type Constants - Hide |
| seSectionPart | 2 | ModelMember Display Type Constants - Section |
| seUndefinedDisplay | 3 | ModelMember Display Type Constants - Undefined |

## ModelMemberTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

ModelMember Type Constants

| Name | Value | Description |
|---|---|---|
| seAssemblyMember | 0 | ModelMember Type Constants - Assembly |
| sePartMember | 1 | ModelMember Type Constants - Part |
| seConstructionMember | 2 | ModelMember Type Constants - Construction |

## ModelNodeTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igPartNode | 0 |  |
| igAssemblyNode | 1 |  |

## PaperSizeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Predefined Values for Paper Size

| Name | Value | Description |
|---|---|---|
| igCustomSheetSize | -2 | Custom |
| igSameAsPrintSetup | -1 | Same As Printer |
| igEngFolioTall | 0 | Folio Tall  (8.5" x 13") |
| igEngFolioWide | 1 | Folio Wide  (13" x 8.5") |
| igEngLegalTall | 2 | Legal Tall  (8.5" x 14") |
| igEngLegalWide | 3 | Legal Wide  (14" x 8.5") |
| igEngExecutiveTall | 4 | Executive Tall  (7.5" x 10.5") |
| igEngExecutiveWide | 5 | Executive Wide  (10.5" x 7.5") |
| igEngStatementTall | 6 | Statement Tall  (5.5" x 8.5") |
| igEngStatementWide | 7 | Statement Wide  (8.5" x 5.5") |
| igEngCom10Tall | 8 | Com-10 Tall  (4.125" x 9.5") |
| igEngCom10Wide | 9 | Com-10 Wide  (9.5" x 4.125") |
| igEngMonarchTall | 10 | Monarch Tall  (3.875" x 7.5") |
| igEngMonarchWide | 11 | Monarch Wide  (7.5" x 3.875") |
| igAnsiATall | 12 | ANSI A Tall  (8.5" x 11") |
| igAnsiAWide | 13 | ANSI A Wide  (11" x 8.5") |
| igAnsiBTall | 14 | ANSI B Tall  (11" x 17") |
| igAnsiBWide | 15 | ANSI B Wide  (17" x 11") |
| igAnsiCTall | 16 | ANSI C Tall  (17" x 22") |
| igAnsiCWide | 17 | ANSI C Wide  (22" x 17") |
| igAnsiDTall | 18 | ANSI D Tall  (22" x 34") |
| igAnsiDWide | 19 | ANSI D Wide  (34" x 22") |
| igAnsiETall | 20 | ANSI E Tall  (34" x 44") |
| igAnsiEWide | 21 | ANSI Architectural E Wide  (48" x 36") |
| igAnsiArchDTall | 22 | ANSI Architectural D Tall  (24" x 36") |
| igAnsiArchDWide | 23 | ANSI Architectural D Wide  (36" x 24") |
| igAnsiArchETall | 24 | ANSI Architectural E Tall  (36" x 48") |
| igAnsiArchEWide | 25 | ANSI Architectural E Wide  (48" x 36") |
| igIsoA5Tall | 26 | ISO A5 Tall  (148mm x 210mm) |
| igIsoA5Wide | 27 | ISO A5 Wide  (210mm x 148mm) |
| igIsoA4Tall | 28 | ISO A4 Tall  (210mm x 297mm) |
| igIsoA4Wide | 29 | ISO A4 Wide  (297mm x 210mm) |
| igIsoA3Tall | 30 | ISO A3 Tall  (297mm x 420mm) |
| igIsoA3Wide | 31 | ISO A3 Wide  (420mm x 297mm) |
| igIsoA2Tall | 32 | ISO A2 Tall  (420mm x 594mm) |
| igIsoA2Wide | 33 | ISO A2 Wide  (594mm x 420mm) |
| igIsoA1Tall | 34 | ISO A1 Tall  (594mm x 841mm) |
| igIsoA1Wide | 35 | ISO A1 Wide  (841mm x 594mm) |
| igIsoA0Tall | 36 | ISO A0 Tall  (841mm x 1189mm) |
| igIsoA0Wide | 37 | ISO A0 Wide  (1189mm x 841mm) |
| igIsoB5Tall | 38 | ISO B5 Tall  (182mm x 257mm) |
| igIsoB5Wide | 39 | ISO B5 Wide  (257mm x 182mm) |
| igIsoB4Tall | 40 | ISO B4 Tall  (250mm x 354mm) |
| igIsoB4Wide | 41 | ISO B4 Wide  (354mm x 250mm) |
| igIsoC5Tall | 42 | ISO C5 Tall  (162mm x 229mm) |
| igIsoC5Wide | 43 | ISO C5 Wide  (229mm x 162mm) |
| igIsoDLTall | 44 | ISO DL Tall  (110mm x 220mm) |
| igIsoDLWide | 45 | ISO DL Wide  (220mm x 110mm) |
| igIsoQuatroTall | 46 | ISO Quatro Tall  (215mm x 275mm) |
| igIsoQuatroWide | 47 | ISO Quatro Wide  (275mm x 215mm) |

## PaperToModelScaleConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Predefined Values for Paper Scale

| Name | Value | Description |
|---|---|---|
| igDefault1To1 | -1 | Default (1:1) |
| igCustomScale | 0 | Custom |
| igMetric50To1 | 1 | 50:1 |
| igMetric20To1 | 2 | 20:1 |
| igMetric10To1 | 3 | 10:1 |
| igMetric5To1 | 4 | 5:1 |
| igMetric2To1 | 5 | 2:1 |
| igMetric1To1 | 6 | 1:1 |
| igMetric1To2 | 7 | 1:2 |
| igMetric1To5 | 8 | 1:5 |
| igMetric1To10 | 9 | 1:10 |
| igMetric1To20 | 10 | 1:20 |
| igMetric1To50 | 11 | 1:50 |
| igMetric1To100 | 12 | 1:100 |
| igMetric1To200 | 13 | 1:200 |
| igMetric1To500 | 14 | 1:500 |
| igMetric1To1000 | 15 | 1:1000 |
| igMetric1To2000 | 16 | 1:2000 |
| igMetric1To5000 | 17 | 1:5000 |
| igMetric1To10000 | 18 | 1:10000 |
| igEng40To1 | 19 | 40:1 |
| igEng20To1 | 20 | 20:1 |
| igEng10To1 | 21 | 10:1 |
| igEng8To1 | 22 | 8:1 |
| igEng4To1 | 23 | 4:1 |
| igEng2To1 | 24 | 2:1 |
| igEng1To1 | 25 | 1:1 |
| igEng1To2 | 26 | 1:2 |
| igEng1To4 | 27 | 1:4 |
| igEng1To8 | 28 | 1:8 |
| igEng1To10 | 29 | 1:10 |
| igEng1To20 | 30 | 1:20 |
| igEng1To40 | 31 | 1:40 |
| igEng1To80 | 32 | 1:80 |
| igEng1To100 | 33 | 1:100 |
| igArch_1_64thInTo1Ft | 34 | 1/64":1' |
| igArch_3_32ndsInTo1Ft | 35 | 3/32":1' |
| igArch_1_8thInTo1Ft | 36 | 1/8":1' |
| igArch_3_16thsInTo1Ft | 37 | 3/16":1' |
| igArch_1_4thInTo1Ft | 38 | 1/4":1' |
| igArch_3_8thsInTo1Ft | 39 | 3/8":1' |
| igArch_1_HalfInTo1Ft | 40 | 1/2":1' |
| igArch_3_4thsInTo1Ft | 41 | 3/4":1' |
| igArch_1InTo1Ft | 42 | 1":1' |
| igArch_3_HalvesInTo1Ft | 43 | 1-1/2":1' |
| igArch_2InTo1Ft | 44 | 2":1' |
| igArch_3InTo1Ft | 45 | 3":1' |

## PaperUnitConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Predefined Values for Paper Units

| Name | Value | Description |
|---|---|---|
| igUnitInches | 0 | Inches |
| igUnitMillimeters | 1 | Millimeters |
| igUnitCentimeters | 2 | Centimeters |

## PartDrawingViewTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Part Drawing View Type Constants

| Name | Value | Description |
|---|---|---|
| sePartDesignedView | 0 | Part Designed Drawing View Type - This is a view of a part with no simplification |
| sePartSimplifiedView | 1 | Part Simplified Drawing View Type - This is a view of a part with simplification |

## PartListEndAngleRepresentationType

*enum* · `{00000000-0000-0000-0000-000000000000}`

End Angle Representation Type.

| Name | Value | Description |
|---|---|---|
| igDefaultRepresentation | 0 | Default Representation. |
| igSignRepresentation | 1 | Sign Representation. |
| igClockwiseRepresentation | 2 | Clockwise Representation. |

## PartsListComponentType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igPartsListComponentType_Parts | 0 |  |
| igPartsListComponentType_Pipes | 1 |  |
| igPartsListComponentType_PipeFittings | 2 |  |
| igPartsListComponentType_FrameMembers | 3 |  |
| igPartsListComponentType_Tubes | 4 |  |

## PartsListType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igTopLevel | 0 |  |
| igAtomic | 1 |  |
| igExploded | 2 |  |

## PrecisionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Predefined Values for Paper Unit Precision

| Name | Value | Description |
|---|---|---|
| igPrecisionOnes | 0 | Whole numbers |
| igPrecisionTenths | 1 | One decimal place |
| igPrecisionHundredths | 2 | Two decimal places |
| igPrecisionThousandths | 3 | Three decimal places |
| igPrecisionTenThousandths | 4 | Four decimal places |
| igPrecisionHalves | 5 | Halves |
| igPrecisionQuarters | 6 | 4ths |
| igPrecisionEighths | 7 | 8ths |
| igPrecisionSixteenths | 8 | 16ths |
| igPrecisionThirtySecondths | 9 | 32nds |

## ProfileValidationStatus

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igProfileStatusValid | 0 |  |
| igProfileStatusInvalid | -1 |  |

## SheetFitConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igFitWorkingGraphicsOnly | 0 |  |
| igFitAll | 1 |  |
| igFitWorkingAndBackgroundGraphics | 2 |  |
| igFitBackgroundGraphicsOnly | 3 |  |
| igFitSheet | 4 |  |

## SheetMetalDrawingViewTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sheet Metal Drawing View Type Constants

| Name | Value | Description |
|---|---|---|
| seSheetMetalDesignedView | 0 | Sheet Metal Designed Drawing View Type - This is a view of a sheet metal part with no simplification |
| seSheetMetalSimplifiedView | 1 | Sheet Metal Simplified Drawing View Type - This is a view of a sheet metal part with simplification |
| seSheetMetalFlatView | 2 | Sheet Metal Flat Drawing View Type - This is a view of a flattened sheet metal part |

## SheetSectionTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igUnknownSection | -1 |  |
| igWorkingSection | 0 |  |
| igBackgroundSection | 1 |  |
| igDrawingViewSection | 2 |  |
| ig2dModelSection | 3 |  |
| igBlockViewSection | 4 |  |

## StyleConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Style Constants

| Name | Value | Description |
|---|---|---|
| seStyleConstantsVisibleReference | 1 | VisibleReference |
| seStyleConstantsCenter | 2 | Center |
| seStyleConstantsCuttingPlane | 3 | Cutting Plane |
| seStyleConstantsDotted | 4 | Dotted |
| seStyleConstantsHidden | 5 | Hidden |
| seStyleConstantsHiddenReference | 6 | HiddenReference |
| seStyleConstantsNormal | 7 | Normal |
| seStyleConstantsPhantom | 8 | Phantom |
| seStyleConstantsTangent | 9 | Tangent |
| seStyleConstantsTangentReference | 10 | TangentReference |
| seStyleConstantsVisible | 11 | Visible |

## TableAnchorPoint

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igUpperLeft | 0 |  |
| igUpperRight | 1 |  |
| igLowerLeft | 2 |  |
| igLowerRight | 3 |  |

## TableTextOrientation

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igHorizontal | 0 |  |
| igRotated | 1 |  |
| igVertical | 2 |  |

## TitlePosition

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igHeader | 0 |  |
| igFooter | 1 |  |
| igFooterAndHeader | 2 |  |
| igNeither | 3 |  |

## ViewOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

View orientation constants

| Name | Value | Description |
|---|---|---|
| igTopView | 1 | View Orientation - Top View |
| igRightView | 2 | View Orientation - Right View |
| igLeftView | 3 | View Orientation - Left View |
| igFrontView | 4 | View Orientation - Front View |
| igBottomView | 5 | View Orientation - Bottom View |
| igBackView | 6 | View Orientation - Back View |
| igTopBackLeftView | 7 | View Orientation - Top Back Left View |
| igTopFrontLeftView | 8 | View Orientation - Top Front Left View |
| igTopFrontRightView | 9 | View Orientation - Top Front Right View |
| igTopBackRightView | 10 | View Orientation - Top Back Right View |
| igBottomBackLeftView | 11 | View Orientation - Bottom Back Left View |
| igBottomFrontLeftView | 12 | View Orientation - Bottom Front Left View |
| igBottomFrontRightView | 13 | View Orientation - Bottom Front Right View |
| igBottomBackRightView | 14 | View Orientation - Bottom Back Right View |
| igDimetricTopBackLeftView | 15 |  |
| igDimetricTopFrontLeftView | 16 |  |
| igDimetricTopFrontRightView | 17 |  |
| igDimetricTopBackRightView | 18 |  |
| igDimetricBottomBackLeftView | 19 |  |
| igDimetricBottomFrontLeftView | 20 |  |
| igDimetricBottomFrontRightView | 21 |  |
| igDimetricBottomBackRightView | 22 |  |
| igTrimetricTopBackLeftView | 23 |  |
| igTrimetricTopFrontLeftView | 24 |  |
| igTrimetricTopFrontRightView | 25 |  |
| igTrimetricTopBackRightView | 26 |  |
| igTrimetricBottomBackLeftView | 27 |  |
| igTrimetricBottomFrontLeftView | 28 |  |
| igTrimetricBottomFrontRightView | 29 |  |
| igTrimetricBottomBackRightView | 30 |  |

## WeldmentDrawingViewTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weldment Drawing View Type Constants

| Name | Value | Description |
|---|---|---|
| seWeldmentMachinedView | 0 | Weldment View Type - Finish Machined Weldment Drawing View |
| seWeldmentWeldedView | 1 | Weldment View Type - Welded Pre-Machined Weldment Drawing View |
| seWeldmentAssembledView | 2 | Weldment View Type - Assembled Weldment Drawing View |

## __MIDL___MIDL_itf_draft_0002_0028_0001

*enum* · `{00000000-0000-0000-0000-000000000000}`

Show/Hide edge override types

| Name | Value | Description |
|---|---|---|
| DVShowHideEdgeOverrideNone | 0 |  |
| DVShowHideEdgeOverrideShow | 1 |  |
| DVShowHideEdgeOverrideHide | 2 |  |
| DVShowHideEdgeOverrideIndeterminant | -1 |  |

