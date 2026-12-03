<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / BreakLinePair

## BreakLinePair

*dispinterface* · `{A6C7276A-39A5-4F8F-9311-BFA057DE538E}`

Represents an occurrence of a BreakLinePair in a DrawingView of a Draft document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Direction` | [BreakLinePairDirConstants](enums.md#breaklinepairdirconstants) | read-only | Returns the direction of the break line pair. |
| `xy1` | `Double` | read-only | Returns the x coordinate for the left breakline or the y value for the bottom breakline depending on the direction of the pair, with respect to the draft view. |
| `xy2` | `Double` | read-only | Returns the x coordinate for the right breakline or the y value for the top breakline depending on the direction of the pair, with respect to the draft view. |
| `Gap` | `Double` | read/write | Returns or sets the gap associated with the break lines in the break line pair. |
| `Type` | [BreakLinePairTypeConstants](enums.md#breaklinepairtypeconstants) | read/write | Returns or sets the type associated with the break line pair. |
| `HeightRatio` | `Double` | read/write | Returns or sets the height ratio associated with the break line pair. |
| `Pitch` | `Double` | read/write | Returns or sets the pitch associated with the break line pair. |
| `Symbols` | `Int` | read/write | Returns or sets the symbols associated with the break line pair. |
| `style` | `String` | read/write | Returns or sets the style associated with the break line pair. |
| `Orientation` | [BreakLinePairOrientConstants](enums.md#breaklinepairorientconstants) | read-only | Returns the orientation of the break line pair. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the break line pair. |
| `GetBreakLines([out] Line1 As Line2d**, [out] Line2 As Line2d**)` | `void` | Returns the two break lines of the break line pair. |
