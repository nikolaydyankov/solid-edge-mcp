<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / DrawingViewStyle

## DrawingViewStyle

*dispinterface* · `{BD37A85D-C0F1-4A6F-813E-637808E64BD9}`

Consists of a group of parameters that control the format and presentation characteristics of captions and lines of drawing views and other view annotations such as, cutting plane line, view plane line and detail envelope.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Description` | `String` | read-only | Returns a user-specified description of the referenced object. |
| `DimensionStyle` | [DimensionStyle*](DimensionStyle.md) | read/write | Sets and returns the dimension style referenced by the drawing view style for settings not defined within the drawing view style itself.  Used by property text in captions. |
| `CodeASSuffix(dvtype As DrawingViewCaptionTypeConstants)` | `String` | read/write | Sets and returns the Suffix (%AS) source string for the specified view type. This is intended for use in a form like %VA-%VA and may include other formatting options, e.g. “()”. |
| `ShowCodeASSuffix(dvtype As DrawingViewCaptionTypeConstants)` | `Boolean` | read/write | Sets and returns the display directive for the Suffix (%AS) source string for the specified view type. |
| `CodeLNAnnotationSheetNumber` | `String` | read/write | Sets and returns the Annotation Sheet Number (%LN) source string.  This is intended for use with %{Annotation Sheet Number\|DV} property text and may include other formatting options, e.g. “()”. |
| `ShowCodeLNAnnotationSheetNumber` | `Boolean` | read/write | Sets and returns the display directive for the AnnotationSheetNumber (%LN) source string. |
| `CodeVSViewScale` | `String` | read/write | Sets and returns the View Scale (%VS) source string.  This is intended for use with %{Primary Scale\|DV} and/or  %{Secondary Scale\|DV} property text and may include other formatting options. |
| `ShowCodeVSViewScale` | `Boolean` | read/write | Sets and returns the display directive for the View Scale source string. |
| `CodeVNViewSheetNumber` | `String` | read/write | Sets and returns the View Sheet Number (%VN) source string.  This is intended for use with %{View Sheet Number\|DV} property text and may include other formatting options. |
| `ShowCodeVNViewSheetNumber` | `Boolean` | read/write | Sets and returns the display directive for the ViewSheetNumber source string. |
| `CodeVRViewRotationAngle` | `String` | read/write | Sets and returns the View Rotation Angle (%VR) source string.  This is intended for use with %{View Angle\|DV} property text and may include other formatting options. |
| `ShowCodeVRViewRotationAngle` | `Boolean` | read/write | Sets and returns the display directive for the View Rotation Angle source string. |
| `CaptionPrimary(dvtype As DrawingViewCaptionTypeConstants)` | `String` | read/write | Sets and returns the primary caption source string to be used by the specified view type. |
| `CaptionSecondary(dvtype As DrawingViewCaptionTypeConstants)` | `String` | read/write | Sets and returns the secondary caption source string to be used by the specified view type. |
| `ShowPrimaryCaption(dvtype As DrawingViewCaptionTypeConstants)` | `Boolean` | read/write | Sets and returns whether the primary caption is shown for the specified view type. |
| `ShowSecondaryCaption(dvtype As DrawingViewCaptionTypeConstants)` | `Boolean` | read/write | Sets and returns whether the secondary caption is shown for the specified view type. |
| `CaptionAnnotation(dvtype As DrawingViewAnnotationTypeConstants)` | `String` | read/write | Sets and returns the caption string to be used by the specified view annotation type. |
| `ShowAnnotationCaption(dvtype As DrawingViewAnnotationTypeConstants)` | `Boolean` | read/write | Sets and returns whether the caption string is shown for the specified view annotation type. |
| `PrimaryCaptionFont` | `String` | read/write | Sets and returns the name of the PrimaryCaption’s font. |
| `PrimaryCaptionFontStyle` | [DimTextFontStyleConstants](enums.md#dimtextfontstyleconstants) | read/write | Sets and returns the style of the font for the PrimaryCaption. |
| `PrimaryCaptionColor` | `Long` | read/write | Sets and returns the color in which PrimaryCaption is displayed. |
| `PrimaryCaptionTextSize` | `Double` | read/write | Sets and returns the text size for the PrimaryCaption. |
| `PrimaryCaptionTextAutoFillBackground` | `Boolean` | read/write | Sets and returns whether background color is used for the PrimaryCaption. |
| `PrimaryCaptionTextAlignment` | [DrawingViewCaptionTextAlignment](enums.md#drawingviewcaptiontextalignment) | read/write | Sets and returns text alignment used for the PrimaryCaption. |
| `SecondaryCaptionFont` | `String` | read/write | Sets and returns the name of the  SecondaryCaption’s font. |
| `SecondaryCaptionFontStyle` | [DimTextFontStyleConstants](enums.md#dimtextfontstyleconstants) | read/write | Sets and returns the style of the font for the SecondaryCaption. |
| `SecondaryCaptionColor` | `Long` | read/write | Sets and returns the color in which SecondaryCaption is displayed. |
| `SecondaryCaptionTextSize` | `Double` | read/write | Sets and returns the text size for the SecondaryCaption. |
| `SecondaryCaptionTextAutoFillBackground` | `Boolean` | read/write | Sets and returns whether background color is used for the SecondaryCaption. |
| `SecondaryCaptionTextAlignment` | [DrawingViewCaptionTextAlignment](enums.md#drawingviewcaptiontextalignment) | read/write | Sets and returns text alignment used for the SecondaryCaption. |
| `ShowPrimarySecondayCaptionSeparator` | `Boolean` | read/write | Sets and returns the display status of the separator line between the primary and secondary captions. |
| `ViewCaptionLocation` | [DimViewCaptionLocationConstants](enums.md#dimviewcaptionlocationconstants) | read/write | Sets and returns the caption location of the drawing view. |
| `CPLCaptionLocation` | [DimViewCPLCaptionLocationConstants](enums.md#dimviewcplcaptionlocationconstants) | read/write | Sets and returns the caption location of the cutting plane line display. |
| `VPLCaptionAtEnd` | `Boolean` | read/write | Sets and returns the caption location of the view plane. |
| `ViewSheetNumberLocation` | [DrawingViewStyleSheetNumberLocationConstants](enums.md#drawingviewstylesheetnumberlocationconstants) | read/write | Sets and returns the Sheet Number Location of the view plane. |
| `ViewBorderLineType` | `String` | read/write | Sets and returns the name of the line type of the drawing view border. |
| `ViewBorderLineWidth` | `Double` | read/write | Sets and returns the line width of  the drawing view border. |
| `ViewAnnotationLineType` | `String` | read/write | Sets and returns the name of the line type of the viewing and cutting plane lines. |
| `ViewAnnotationLineWidth` | `Double` | read/write | Sets and returns the line width of the viewing and cutting plane lines. |
| `TerminatorDisplay` | [DimTermDisplayTypeConstants](enums.md#dimtermdisplaytypeconstants) | read/write | Sets and returns the terminator display. |
| `TerminatorType` | [DimTermTypeConstants](enums.md#dimtermtypeconstants) | read/write | Sets and returns the type of terminator for both origin and measure. |
| `TerminatorSize` | `Double` | read/write | Sets and returns the size of the terminator for the referenced DrawingViewStyle object. |
| `ThinTerminatorLines` | `Boolean` | read/write | Sets and returns the thin/thick direction lines of cutting plane line or view plane lines. |
| `CuttingPlaneLineDisplay` | [DimViewCuttingPlaneDisplayTypeConstants](enums.md#dimviewcuttingplanedisplaytypeconstants) | read/write | Sets and returns the direction of the terminator. |
| `CuttingPlaneLineDisplayStyle` | [CuttingPlaneLineDisplayStyleConstants](enums.md#cuttingplanelinedisplaystyleconstants) | read/write | Sets and returns the display style for the cutting plane. |
| `ThickLineLengthRatio` | `Double` | read/write | Sets and returns multiplication factor for the line length. Ex. line length = ThickLineLengthRatio x font size. |
| `CuttingPlaneLineArrowOffset` | `Double` | read/write | Sets and returns offset distance (0.0 - 1.0) for the arrow terminator. |
| `ViewPlaneLineDisplay` | [DimViewPlaneDisplayTypeConstants](enums.md#dimviewplanedisplaytypeconstants) | read/write | Sets and returns the number of terminator lines displayed for view plane. |
| `Parent` | `String` | read/write | Sets and returns the name of the parent style. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

