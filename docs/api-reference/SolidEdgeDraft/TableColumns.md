<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / TableColumns

## TableColumns

*dispinterface* · `{36444AA2-B43C-4CD5-8528-49E7B4ED064C}`

Collection of Table Column objects.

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
| `Item(Index As Variant)` | [TableColumn*](TableColumn.md) | The items in a collection. |
| `Add(Index As Variant, after As Boolean)` | [TableColumn*](TableColumn.md) |  |
