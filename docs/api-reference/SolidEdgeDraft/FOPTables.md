<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / FOPTables

## FOPTables

*dispinterface* · `{F8A87F4D-F7B1-45D4-A708-05B32C553311}`

Represents a collection of FOPTable objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [FOPTable*](FOPTable.md) | The items in a collection. |
| `Add(pDrawingView As DrawingView*)` | [FOPTable*](FOPTable.md) | Adds an occurrence of the referenced object. |
