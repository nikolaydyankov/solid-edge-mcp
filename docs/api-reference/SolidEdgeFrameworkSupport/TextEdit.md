<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / TextEdit

## TextEdit

*dispinterface* · `{02A24700-98E7-11CE-93F4-080036373002}`

A virtual object that has common methods and properties to act on the text data of the associated text.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Language` | `Long` | read/write | Sets and returns the language in which the text is written. |
| `TextSize` | `Double` | read/write | Sets and returns the size of the text for the referenced object. |
| `AspectRatio` | `Double` | read/write | Sets and returns the character width-to-charager height ratio. |
| `Bold` | `Boolean` | read/write | Specifies whether or not the associated text is bold. |
| `Italic` | `Boolean` | read/write | Specifies whether or not the associated text is italic. |
| `UnderLine` | `Boolean` | read/write | Specifies whether or not the associated text is underlined. |
| `SubScript` | `Boolean` | read/write | Specifies whether or not the associated text is subscripted. |
| `SuperScript` | `Boolean` | read/write | Specifies whether or not the associated text is superscripted. |
| `Font` | `String` | read/write | Sets and returns the name of the font. |
| `CharacterSpacing` | `Double` | read/write | Sets and returns the spacing between characters for the associated text. |
| `VerticalPosition` | `Double` | read/write | Sets and returns the vertical position of superscript and subscript text. |
| `Color` | `Long` | read/write | Sets or returns the color of the referenced text. |
| `HorizontalAlignment` | [TextHorizontalAlignmentConstants](enums.md#texthorizontalalignmentconstants) | read/write | Sets and returns the horizontal alignment of the text within a paragraph. |
| `Bullet` | `Boolean` | read/write | Specifies whether or not paragraph bulleting is turned on. |
| `Number` | `Boolean` | read/write | Specifies whether or not paragraph numbering is turned on. |
| `RightIndent` | `Double` | read/write | Sets and returns the distance from the right margin to the end of the line. |
| `LeftIndent` | `Double` | read/write | Sets and returns the distance from the left margin to the end of the line. |
| `FirstLineIndent` | `Double` | read/write | Sets and returns the distance from the margin to the start of the line. |
| `LineSpacing` | `Double` | read/write | Sets and returns the amount of space between two lines in a paragraph for the referenced object. |
| `BeforeSpacing` | `Double` | read/write | Sets and returns the amount of space above the first line of the paragraph for the referenced text object. |
| `AfterSpacing` | `Double` | read/write | Sets and returns the amount of space below the first line of the paragraph for the referenced text object. |
| `IsEmpty` | `Boolean` | read-only | Specifies whether or not the referenced object is empty. |
| `Characters` | `String` | read/write | Sets and returns character data for the referenced TextEdit object. |
| `InsertIndex` | `Long` | read/write | Sets and returns the index at which the next character will be inserted for the referenced TextEdit object. |
| `TabCount` *(hidden)* | `Int` | read-only | Returns the number of tabs that exist for the referenced TextEdit object. |
| `TextScale` | `Double` | read/write | Sets and returns the text scale of the object. |
| `SpecialIndentType` | [TextSpecialIndentTypeConstants](enums.md#textspecialindenttypeconstants) | read/write | Sets and returns the Special Indent type None, First line, or Hanging |
| `LineSpacingType` | [TextLineSpacingTypeConstants](enums.md#textlinespacingtypeconstants) | read/write | Sets and returns the Line Spacing type for the referenced TextBox object. |
| `NumberingStartValue` | `Int` | read/write | Sets the start value for the referenced numbered list |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `TabStop(Type As TextTabTypeConstants, Distance As Double)` *(hidden)* | `void` | Creates a tab stop with the text editor. |
| `SetTabStop(Index As Int, Type As TextTabTypeConstants, Distance As Double)` *(hidden)* | `void` | Repositions and redefines the type of an existing tab. |
| `GetTabStop(Index As Int, [out] Type As TextTabTypeConstants*, Distance As Double*)` *(hidden)* | `void` | Returns the position and type of an existing tab. |
| `ClearTabStops()` *(hidden)* | `void` | Removes all tab stop definitions from the referenced TextEdit object. |
| `SetSelect(Start As Long, End As Long, option As TextSelectConstants)` | `void` | Assigns the selection range start and end values. |
| `GetSelect([out] Start As Long*, [out] End As Long*)` | `void` | Returns the current selection range. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Paste()` | `void` | Copies the data from the system clipboard to the referenced object. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Clear()` | `void` | Removes the currently active text from the editor. |
| `PointInsideBox(x As Double, y As Double, z As Double)` | `Boolean` | Returns True if the specified point lies inside the referenced TextBox object. |
| `InsertFraction(UpperText As String, LowerText As String, typeOption As TextFractionTypeConstants, alignOption As TextFractionAlignConstants, fractionSize As TextFractionSizeConstants)` | `void` | Inserts the fraction at insert index |
| `GetFraction([out] Flag As Boolean*, [out] UpperText As String*, [out] LowerText As String*, [out] typeOption As TextFractionTypeConstants*, [out] alignOption As TextFractionAlignConstants*, [out] fractionSize As TextFractionSizeConstants*)` | `void` | Returns the fraction data if it is there at insert index |
| `SetBulletList(Value As TextBulletTypeConstants)` | `void` | Assigns the bullet to the paragraph selection |
| `GetBulletList([out] Flag As Boolean*, [out] Value As TextBulletTypeConstants*)` | `void` | Returns whether the paragraph selection has bulleted list and its data if exists |
| `SetNumberList(Type As TextNumberTypeConstants, format As TextNumberFormatConstants, align As TextNumberJustificationConstants)` | `void` | Creates the numbered list over the paragraph selection |
| `GetNumberList([out] Flag As Boolean*, [out] Type As TextNumberTypeConstants*, [out] format As TextNumberFormatConstants*, [out] align As TextNumberJustificationConstants*)` | `void` | Returns whether the paragraph selection has numbered list and its data if exists |
| `SetNoList()` | `void` | Removes the number or bullet list for the paragraphs in selction range |
| `IncreaseIndent()` | `void` | Increase the left indent of paragraphs in slection range |
| `DecreaseIndent()` | `void` | Decrease the left indent of paragraphs in slection range |
| `RestartNumbering()` | `void` | Starts a new numbered sequence in the list |
| `ContinueNumbering()` | `void` | Adds the selcted paragraphs to the last list and continues the numbered sequence |
