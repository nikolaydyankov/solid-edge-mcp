<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / SelectedSheets

## SelectedSheets

*dispinterface* · `{5EEF1291-04A8-11CF-829F-0800366E0402}`

Represents a collection of currently selected sheets.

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
