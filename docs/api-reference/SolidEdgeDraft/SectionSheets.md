<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / SectionSheets

## SectionSheets

*dispinterface* · `{C39CAE50-5FB0-11CE-956A-08003601DFE5}`

Represents a collection of sheets that exist in a section.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Sheet*](Sheet.md) | The items in a collection. |
