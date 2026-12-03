<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / BlockTables

## BlockTables

*dispinterface* · `{98975961-4F99-4DC1-B19E-AE7215F061C0}`

Represents a collection of BlockTable objects.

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
| `Item(Index As Variant)` | [BlockTable*](BlockTable.md) | The items in a collection. |
| `AddByActiveSheet(SavedSettings As String, AutoBalloon As Long)` | [BlockTable*](BlockTable.md) | Adds an occurrence of the referenced object. |
| `AddByDrawingView(DrawingView As DrawingView*, SavedSettings As String, AutoBalloon As Long, BlocksInView As Long)` | [BlockTable*](BlockTable.md) | Adds an occurrence of the referenced object. |
| `AddByUserSelection(SavedSettings As String, AutoBalloon As Long)` | [BlockTable*](BlockTable.md) | Adds an occurrence of the referenced object. |
