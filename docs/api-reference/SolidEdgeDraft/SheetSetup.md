<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / SheetSetup

## SheetSetup

*dispinterface* · `{A1BA2BC0-41EA-11CE-BB8E-08003601BB4E}`

Represents a sheet setup description.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | [Sheet*](Sheet.md) | read-only | Returns the parent object for the referenced object. |
| `BottomMargin` *(hidden)* | `Double` | read/write | Sets and returns the bottom margin distance for the referenced SheetSetup object. |
| `FirstPageNumber` *(hidden)* | `Long` | read/write | Sets and returns the number to use for the first page of the document for the referenced SheetSetup object. |
| `LeftMargin` *(hidden)* | `Double` | read/write | Sets and returns the left margin distance for the referenced SheetSetup object. |
| `PaperUnits` *(hidden)* | [PaperUnitConstants](enums.md#paperunitconstants) | read/write | Sets and returns the unit type that the user interface should use when specifying paper sizes. |
| `PaperUnitsPrecision` *(hidden)* | [PrecisionConstants](enums.md#precisionconstants) | read/write | Sets and returns the display level of precision for paper unit-based values. |
| `RightMargin` *(hidden)* | `Double` | read/write | Sets and returns the right margin distance for the referenced SheetSetup object. |
| `ScaleOption` *(hidden)* | [PaperToModelScaleConstants](enums.md#papertomodelscaleconstants) | read/write | Sets and returns an option that identifies how the drawing scale will be specified. |
| `SheetHeight` | `Double` | read/write | Sets and returns the height of the sheet for the referenced SheetSetup object. |
| `SheetSizeOption` | [PaperSizeConstants](enums.md#papersizeconstants) | read/write | Sets and returns the size of the sheet. |
| `SheetWidth` | `Double` | read/write | Sets and returns the width of the sheet. |
| `TopMargin` *(hidden)* | `Double` | read/write | Sets and returns the top margin distance for the referenced SheetSetup object. |
| `DefaultDrawingViewScaleOption` | [PaperToModelScaleConstants](enums.md#papertomodelscaleconstants) | read/write | Sets and returns the default drawing view scale option. |
| `DrawingViewForSheetScale` | `Object` | read/write | Drawing View from which sheet scale will be derived. |
| `IsManualSheetScale` | `Boolean` | read-only | Returns true if sheet scale is not controlled by a drawing view. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetScale(PaperRatioComponent As Double, ModelRatioComponent As Double)` *(hidden)* | `void` | Sets the scale of the referenced object. |
| `GetScale([out] PaperRatioComponent As Double*, [out] ModelRatioComponent As Double*)` *(hidden)* | `void` | Returns the scale of the referenced object. |
| `GetScaleFactor()` *(hidden)* | `Double` | Returns the paper-to-model scale ratio. |
| `SetDefaultDrawingViewScale(PaperRatioComponent As Double, ModelRatioComponent As Double)` | `void` | Manually sets the default drawing view scale. This call has no effect if the scale is being derived from a drawing view. |
| `GetDefaultDrawingViewScale([out] PaperRatioComponent As Double*, [out] ModelRatioComponent As Double*)` | `void` | Gets the default drawing view scale. |
| `GetDefaultDrawingViewScaleFactor()` | `Double` | Gets the default drawing view scale factor. |
| `ClearDrawingViewForSheetScale()` | `void` | Allows the user to set the sheet scale manually through SetDefaultDrawingViewScale |
