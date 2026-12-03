<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / TextCharStyle

## TextCharStyle

*dispinterface* · `{5684E0E3-24DE-11CF-A80A-080036D40102}`

Contains a set of character characteristics that can be applied as a set to the active text.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Description(paperUnits As Long, Precision As Long)` | `String` | read-only | Returns a user-specified description of the referenced object. |
| `Units` | `Long` | read/write | Sets and returns the units in which the line width is defined. |
| `Color` | `Long` | read/write | Sets and returns the color in which the active object is drawn. |
| `Parent` | `String` | read/write | Returns the parent object for the referenced object. |
| `FontName` | `String` | read/write | Sets and returns the font name for the referenced TextCharStyle object. |
| `Style` | `Long` | read/write | Gets/Sets the Style of the text style (Bold, Italic, Bold Italic, Regular). |
| `UnderlineStyle` | `Long` | read/write | Sets and returns the style of the underline for the referenced TextCharStyle object. |
| `LangID` | `Long` | read/write | Sets and returns the language identification of the active text for the referenced TextCharStyle object. |
| `TextSize` | `Double` | read/write | Sets and returns the size of the text for the referenced object. |
| `AspectRatio` | `Double` | read/write | Sets and returns aspect ratio of the text for the referenced TextCharStyle object. Value of aspect ratio must be greater than zero |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetTextSize(TextSize As Double, SizeType As Long)` | `void` | Sets the text size and type for the referenced TextCharStyle object. |
| `GetTextSize([out] TextSize As Double*, [out] SizeType As Long*)` | `void` | Returns the text size and type for the referenced TextCharStyle object. |
