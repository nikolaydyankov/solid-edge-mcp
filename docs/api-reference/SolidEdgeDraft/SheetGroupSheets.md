<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / SheetGroupSheets

## SheetGroupSheets

*dispinterface* · `{04848584-D011-4411-8AD5-FF51D41C72E3}`

A collection of working sheets belonging to a sheet group.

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
