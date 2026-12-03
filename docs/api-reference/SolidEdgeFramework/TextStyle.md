<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / TextStyle

## TextStyle

*dispinterface* · `{C47B7D13-EC6B-11CE-A7C0-080036D40102}`

Contains characteristics to apply to the active paragraph.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Description(paperUnits As Long, Precision As Long)` | `String` | read-only | Returns a user-specified description of the referenced object. |
| `Units` | `Long` | read/write | Sets and returns the units in which the line width is defined. |
| `Parent` | `String` | read/write | Returns the parent object for the referenced object. |
| `Alignment` | `Long` | read/write | Sets and returns the type of text alignment for the referenced TextStyle object. |
| `BeforeSpacing` | `Double` | read/write | Sets and returns the amount of space above the first line of the paragraph for the referenced text object. |
| `AfterSpacing` | `Double` | read/write | Sets and returns the amount of space below the last line of the paragraph for the referenced text object. |
| `LineSpacing` | `Double` | read/write | Gets/Sets the Line spacing of the text style. |
| `Tabs` *(hidden)* | `Double` | read/write | Sets and returns the tab distance of the text style for the referenced TextStyle object. |
| `CharStyleName` | `String` | read/write | Sets and returns the character style of the referenced TextStyle object. |
| `NumberJustification` | [TextStyleNumberJustificationConstants](enums.md#textstylenumberjustificationconstants) | read/write | Sets and returns the number justification for the referenced TextStyle object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetLineLeading(leading As Double, leadingType As Long)` | `void` | Sets the line leading and type for the referenced TextStyle object. |
| `GetLineLeading([out] leading As Double*, [out] leadingType As Long*)` | `void` | Returns the line leading and type for the referenced TextStyle object. |
