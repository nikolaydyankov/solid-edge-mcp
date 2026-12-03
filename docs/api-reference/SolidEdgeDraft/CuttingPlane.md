<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / CuttingPlane

## CuttingPlane

*dispinterface* · `{4BB99F75-67F5-4374-BF75-C264B8832BB5}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `DisplayCaption` | `Boolean` | read/write |  |
| `Caption` | `String` | read/write |  |
| `DisplayType` | [DimViewCuttingPlaneDisplayTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimviewcuttingplanedisplaytypeconstants) | read/write |  |
| `TextFont` | `String` | read/write |  |
| `TextFontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write |  |
| `TextHeight` | `Double` | read/write |  |
| `TextRatio` | `Double` | read/write |  |
| `TextColor` | `Long` | read/write |  |
| `StyleName` | `String` | read/write |  |
| `TerminatorType` | [DimTermTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimtermtypeconstants) | read/write |  |
| `TerminatorRatio` | `Double` | read/write |  |
| `LineWidth` | `Double` | read/write |  |
| `LineType` | `String` | read/write |  |
| `CaptionDefinitionText` | `String` | read/write | Sets and returns the definition text for the caption. Definition text can contain codes for Property Text and Symbols. |
| `CaptionDisplayedText` | `String` | read-only | Returns the text for the caption as displayed after processing Property Text and Symbols. |
| `SourceDrawingView` | [DrawingView*](DrawingView.md) | read-only | Returns the DrawingView object from which the detail drawing view is derived. |
| `ViewSheetNumberDefinitionText` | `String` | read/write | Sets and returns the View Sheet Number (%VN) definition string.  This is intended for use with %{View Sheet Number\|DV} property text and may include other formatting options. |
| `DisplayViewSheetNumber` | `Boolean` | read/write | Sets and returns whether the ViewSheetNumber definition string is displayed in the caption. |
| `ViewSheetNumberLocation` | [DrawingViewStyleSheetNumberLocationConstants](../SolidEdgeFrameworkSupport/enums.md#drawingviewstylesheetnumberlocationconstants) | read/write | Sets and returns the Sheet Number Location of the cutting plane. |
| `LineDisplayStyle` | [CuttingPlaneLineDisplayStyleConstants](../SolidEdgeFrameworkSupport/enums.md#cuttingplanelinedisplaystyleconstants) | read/write | Sets and returns the display style for the cutting plane. |
| `ThickLineLengthRatio` | `Double` | read/write | Sets and returns multiplication factor for the line length. Ex. line length = ThickLineLengthRatio x font size. |
| `ThickLineArrowOffset` | `Double` | read/write | Sets and returns offset distance (0.0 - 1.0) for the arrow terminator. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `ViewSide` | [SectionViewProfileSide](../SolidEdgeFramework/enums.md#sectionviewprofileside) | read/write | Specifies the side of the free end of the fold segment that determines the direction of the view. |
| `FoldSegment` | `Long` | read/write | Specifies the 1-based index of the segment that defines the fold direction of the view. |
| `SectionView` | [DrawingView*](DrawingView.md) | read-only | Returns the section view associated with the cutting plane line. |
| `Profile` | [DraftProfile*](DraftProfile.md) | read-only | Returns the profile associated with the parent object. |
| `Auto` | `Boolean` | read/write | Gets or sets whether or not IsAutoName is activated on a particular drawing view. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetFoldLineWithViewDirection([out] LineStartX As Double*, [out] LineStartY As Double*, [out] LineEndX As Double*, [out] LineEndY As Double*, [out] ViewDirectionX As Double*, [out] ViewDirectionY As Double*)` | `void` | Returns the start position, end position and the view direction of the section line. In case of multiple segments in the section line, the positions correspond to the end points of the active segment. |
| `GetCaptionPosition(CaptionAtStartOfLine As Boolean, [out] x As Double*, [out] y As Double*)` | `void` | Returns the x and y co-ordinates of the cutting plane's caption in sheet space. |
| `SetCaptionPosition(CaptionAtStartOfLine As Boolean, x As Double, y As Double)` | `void` | Sets the x and y co-ordinates of the cutting plane's caption in sheet space. |
| `CreateView([SectionType As DraftSectionViewType = 0])` | [DrawingView*](DrawingView.md) | Creates an empty out-of-date section view. |
