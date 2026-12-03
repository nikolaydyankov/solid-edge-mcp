<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DetailEnvelope

## DetailEnvelope

*dispinterface* · `{D2BAA3A0-E799-11CE-90AF-08003601EB9A}`

Provides methods and properties of a detail view envelope object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `DisplayCaption` | `Boolean` | read/write | Specifies whether or not the caption of the referenced object is displayed. |
| `SourceDrawingView` | [DrawingView*](DrawingView.md) | read-only | Returns the DrawingView object from which the detail drawing view is derived. |
| `Caption` | `String` | read/write | Sets and returns the caption of the referenced object. |
| `Diameter` | `Double` | read/write | Sets and returns the diameter of the referenced object. |
| `LineWidth` | `Double` | read/write | Sets and returns the line width (in paper space units) for the referenced object. |
| `LineType` | `String` | read/write | Sets and returns the line display type of the drawing view. |
| `TextFont` | `String` | read/write | Sets and returns the text font of the caption of the referenced object. |
| `TextFontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write | Sets and returns the text font style of the caption of the referenced object. |
| `TextHeight` | `Double` | read/write | Sets and returns the text height of the caption of the referenced object. |
| `TextRatio` | `Double` | read/write | Sets and returns the text ratio of the caption of the referenced object. |
| `TextColor` | `Long` | read/write | Sets and returns the color of the text for the caption of the referenced object. |
| `StyleName` | `String` | read/write | Sets and returns the name of the style that is applied to the referenced object. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `DisplayStandard` | [DetailEnvelopeStandardConstants](enums.md#detailenvelopestandardconstants) | read/write | Specifies the standard for displaying the detail envelope. |
| `DisplayAsCircle` | `Boolean` | read/write | Specifies whether to always display the detail envelope as a circle, even when the envelope's geometry is not a circle. |
| `CaptionDefinitionText` | `String` | read/write | Sets and returns the definition text for the caption. Definition text can contain codes for Property Text and Symbols. |
| `CaptionDisplayedText` | `String` | read-only | Returns the text for the caption as displayed after processing Property Text and Symbols. |
| `ViewSheetNumberDefinitionText` | `String` | read/write | Sets and returns the View Sheet Number (%VN) definition string.  This is intended for use with %{View Sheet Number\|DV} property text and may include other formatting options. |
| `DisplayViewSheetNumber` | `Boolean` | read/write | Sets and returns whether the ViewSheetNumber definition string is displayed in the caption. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `DetailView` | [DrawingView*](DrawingView.md) | read-only | Returns the detail view associated with the detail envelope. |
| `Profile` | [DraftProfile*](DraftProfile.md) | read-only | Returns the profile associated with the parent object. |
| `Auto` | `Boolean` | read/write | Gets or sets whether or not IsAutoName is activated on a particular drawing view. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetCenterPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the point that is the center of the referenced object. |
| `SetCenterPoint(x As Double, y As Double)` | `void` | Relocates the center point of the specified object. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `Range([out] min_x As Double*, [out] min_y As Double*, [out] max_x As Double*, [out] max_y As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `GetCaptionPosition([out] x As Double*, [out] y As Double*)` | `void` | Returns the x and y co-ordinates of the detail envelope's caption in sheet space. |
| `SetCaptionPosition(x As Double, y As Double)` | `void` | Sets the x and y co-ordinates of the detail envelope's caption in sheet space. |
