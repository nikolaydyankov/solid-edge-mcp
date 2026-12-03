<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / TableCell

## TableCell

*dispinterface* · `{5B0C45C9-7E64-43B6-822F-195024DD7C2D}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `value` | `String` | read/write | Gets or sets the cell text. |
| `FontName` | `String` | read/write | Gets or sets the font name override for the cell. |
| `FontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write | Gets or sets the font style override for the cell. |
| `Underline` | `Boolean` | read/write | Gets or sets whether to underline the cell text. |
| `HorizontalAlignment` | [TextHorizontalAlignmentConstants](../SolidEdgeFrameworkSupport/enums.md#texthorizontalalignmentconstants) | read/write | Gets or sets the horizontal alignment override for the cell. |
| `VerticalAlignment` | [TextVerticalAlignmentConstants](../SolidEdgeFrameworkSupport/enums.md#textverticalalignmentconstants) | read/write | Gets or sets the vertical alignment override for the cell. |
| `AllowCellOverrides` | `Boolean` | read/write | Gets or sets whether to overrides to the cell value. |
| `FontSize` | `Double` | read-only | Gets the font size override for the cell. |
| `PropertyText` | `String` | read-only | Gets Property Text for the cell. |
| `IsOverridden` | `Boolean` | read-only | Gets whether cell is overridden or not. |

