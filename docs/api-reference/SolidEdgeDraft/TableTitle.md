<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / TableTitle

## TableTitle

*dispinterface* · `{9FCF811C-B8BF-4E36-B045-24B6E3F017FE}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Index` | `Long` | read-only | Gets the index of this title. |
| `Position` | [TitlePosition](enums.md#titleposition) | read/write | Gets or sets the position of the title. |
| `value` | `String` | read/write | Gets or sets the title text. |
| `Alignment` | [TextHorizontalAlignmentConstants](../SolidEdgeFrameworkSupport/enums.md#texthorizontalalignmentconstants) | read/write | Gets or sets the horizontal alignment of the title. |
| `FitToWidth` | `Boolean` | read/write | Gets or sets whether to fit the title contents to the width of the page. |
| `FontName` | `String` | read/write | Gets or sets the font name override for the title. |
| `FontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write | Gets or sets the font style override for the title. |
| `FontSize` | `Double` | read/write | Gets or sets the font size override for the title. |
| `RowHeight` | `Double` | read-only | Get the Row height for title. |
| `Underline` | `Boolean` | read-only | Gets whether the title text is underlined or not. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
