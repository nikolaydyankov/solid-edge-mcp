<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ViewPlane

## ViewPlane

*dispinterface* · `{E3452040-D0DF-11CE-90AC-08003601EB9A}`

Provides methods and properties that extend to an auxiliary DrawingView object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `DisplayCaption` | `Boolean` | read/write | Specifies whether or not the caption of the referenced object is displayed. |
| `SourceDrawingView` | [DrawingView*](DrawingView.md) | read-only | Returns the DrawingView object from which the detail drawing view is derived. |
| `Caption` | `String` | read/write | Sets and returns the caption of the referenced object. |
| `DisplayType` | [DimViewPlaneDisplayTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimviewplanedisplaytypeconstants) | read/write | Sets and returns the display type for the referenced object. |
| `TextFont` | `String` | read/write | Sets and returns the text font of the caption of the referenced object. |
| `TextFontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write | Sets and returns the text font style of the caption of the referenced object. |
| `TextHeight` | `Double` | read/write | Sets and returns the text height of the caption of the referenced object. |
| `TextRatio` | `Double` | read/write | Sets and returns the text ratio of the caption of the referenced object. |
| `TextColor` | `Long` | read/write | Sets and returns the color of the text for the caption of the referenced object. |
| `StyleName` | `String` | read/write | Sets and returns the name of the style that is applied to the referenced object. |
| `TerminatorType` | [DimTermTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimtermtypeconstants) | read/write | Sets and returns the type of terminator for both origin and measure for the referenced DimensionStyle object. |
| `TerminatorRatio` | `Double` | read/write | Sets and returns the terminator ratio for the active ViewPlane object. |
| `LineWidth` | `Double` | read/write | Sets and returns the line width (in paper space units) for the referenced object. |
| `LineType` | `String` | read/write | Sets and returns the line display type of the drawing view. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `CaptionDefinitionText` | `String` | read/write | Sets and returns the definition text for the caption. Definition text can contain codes for Property Text and Symbols. |
| `CaptionDisplayedText` | `String` | read-only | Returns the text for the caption as displayed after processing Property Text and Symbols. |
| `ViewSheetNumberDefinitionText` | `String` | read/write | Sets and returns the View Sheet Number (%VN) definition string.  This is intended for use with %{View Sheet Number\|DV} property text and may include other formatting options. |
| `DisplayViewSheetNumber` | `Boolean` | read/write | Sets and returns whether the ViewSheetNumber definition string is displayed in the caption. |
| `ViewSheetNumberLocation` | [DrawingViewStyleSheetNumberLocationConstants](../SolidEdgeFrameworkSupport/enums.md#drawingviewstylesheetnumberlocationconstants) | read/write | Sets and returns the Sheet Number Location of the view plane. |
| `Auto` | `Boolean` | read/write | Gets or sets whether or not IsAutoName is activated on a particular drawing view. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `Range([out] min_x As Double*, [out] min_y As Double*, [out] max_x As Double*, [out] max_y As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `GetFoldLineWithViewDirection([out] LineStartX As Double*, [out] LineStartY As Double*, [out] LineEndX As Double*, [out] LineEndY As Double*, [out] ViewDirectionX As Double*, [out] ViewDirectionY As Double*)` | `void` | Returns the start position, end position and the view direction of the foldline. |
| `GetViewLineWithArrowDirection([out] LineStartX As Double*, [out] LineStartY As Double*, [out] LineEndX As Double*, [out] LineEndY As Double*, [out] ArrowDirectionX As Double*, [out] ArrowDirectionY As Double*)` | `void` | Returns the start position, end position and the arrow direction of the view plane line. The start position is same as end position when DisplayType = igDimViewPlaneLineDisplaySingle. The view direction vector's length corresponds to the length of the arrow. |
| `GetCaptionPosition(CaptionAtStartOfLine As Boolean, [out] x As Double*, [out] y As Double*)` | `void` | Returns the x and y co-ordinates of the view plane's caption in sheet space. |
| `SetCaptionPosition(CaptionAtStartOfLine As Boolean, x As Double, y As Double)` | `void` | Sets the x and y co-ordinates of the view plane's caption in sheet space. |
| `SetAuxiliaryViewArrowPosition(startPosX As Double, startPosY As Double, endPosX As Double, endPosY As Double)` | `void` | Sets the arrow start position (x1,y1) and end position (x2,y2) for auxiliary view. |
