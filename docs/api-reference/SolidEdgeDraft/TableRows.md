<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / TableRows

## TableRows

*dispinterface* · `{897097CC-09AA-4F6A-9DC4-1E6BB2BF1CB8}`

Collection of Table Row objects.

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
| `Item(Index As Variant)` | [TableRow*](TableRow.md) | The items in a collection. |
| `Add(Index As Variant, after As Boolean)` | [TableRow*](TableRow.md) |  |
