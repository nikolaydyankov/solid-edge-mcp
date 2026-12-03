<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DraftBendTables

## DraftBendTables

*dispinterface* · `{570DF120-72DB-11DF-93F2-0800200C9A66}`

Represents a collection of DraftBendTable objects.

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
| `Item(Index As Variant)` | [DraftBendTable*](DraftBendTable.md) | The items in a collection. |
| `Add(DrawingView As DrawingView*, SavedSettings As String, AutoBalloon As Long, CreateDraftBendTable As Long)` | [DraftBendTable*](DraftBendTable.md) | Adds an occurrence of the referenced object. |
