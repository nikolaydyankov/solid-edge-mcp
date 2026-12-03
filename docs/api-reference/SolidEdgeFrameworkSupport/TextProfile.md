<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / TextProfile

## TextProfile

*dispinterface* · `{98A9BE78-FFFD-47D8-82EB-D0BC228E2A38}`

A TextProfile object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Text` | `String` | read/write | Sets and returns the text of the referenced TextProfile object. |
| `FontName` | `String` | read/write | Sets and returns the name of the font. |
| `TextSize` | `Double` | read/write | Sets and returns the size of the associated text. |
| `AnchorPointLocation` | [AnchorPointLocationConstants](enums.md#anchorpointlocationconstants) | read/write | Sets and returns the anchor point location of the referenced TextProfile object. |
| `LetterSpacing` | `Double` | read/write | Sets and returns the spacing between letters for the associated text. |
| `LineSpacing` | `Double` | read/write | Sets and returns the spacing between lines for the associated text. |
| `Margin` | `Double` | read/write | Sets and returns the margin of the associated text. |
| `Smoothness` | `Int` | read/write | Sets and returns the smoothness of the associated text. Range is [100,4500], where 100 is smoothest and 4500 is coarsest. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetCharCount([out] NumChars As Long*)` | `void` | Returns the number of characters in the text profile. |
| `GetCharCurveCount(CharIndex As Int, [out] NumCurves As Long*)` | `void` | Returns the number of curves in the character at the given index. |
| `GetCharStrokedCurveData(CharIndex As Int, CurveIndex As Int, [[out] NumNodes As Long*], [[out] Nodes As Variant*], [[out] NumPoles As Long*], [[out] Poles As Variant*], [[out] Knots As Variant*], [[out] Rational As Variant*], [[out] Weights As Variant*], [[out] Degree As Long*], [[out] Form As Geom2dFormConstants*], [[out] Scope As Geom2dScopeConstants*])` | `void` | Returns stroked curve data of the curve at the given index of the character at the given index. |
| `GetBoldState(CharIndex As Int, [out] IsBold As Boolean*)` | `void` | Returns the bold state of the text character at the given index. |
| `GetItalicState(CharIndex As Int, [out] IsItalic As Boolean*)` | `void` | Returns the italic state of the text character at the given index. |
| `GetAlignment(TextLineIndex As Int, [out] JustifValue As TextNumberJustificationConstants*)` | `void` | Returns the justification (left, center, or right) of the line of text selected by the text line index. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `GetAnchorPoint([out] x As Double*, [out] y As Double*)` | `void` | Returns the anchor point of the referenced TextProfile object. |
| `SetAnchorPoint(x As Double, y As Double)` | `void` | Sets the anchor point of the referenced TextProfile object. |
| `SetAlignment(TextLineIndex As Int, JustifValue As TextNumberJustificationConstants)` | `void` | Sets the text profile allignement. |
| `SetBoldState(startCharIndex As Int, endCharIndex As Int, IsBold As Boolean)` | `void` | Sets the text profile Bold font. |
| `SetItalicState(startCharIndex As Int, endCharIndex As Int, IsItalic As Boolean)` | `void` | Sets the text profile Italic font. |
