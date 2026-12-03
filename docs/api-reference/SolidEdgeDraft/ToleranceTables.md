<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ToleranceTables

## ToleranceTables

*dispinterface* · `{06475741-4BB7-4224-A9C6-14A8225F9095}`

Represents a collection of ToleranceTable objects.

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
| `Item(Index As Variant)` | [ToleranceTable*](ToleranceTable.md) | The items in a collection. |
| `AddByActiveSheet(SavedSettings As String)` | [ToleranceTable*](ToleranceTable.md) | Adds an occurrence of the referenced object. |
| `AddByDrawingView(DrawingView As DrawingView*, SavedSettings As String, DimensionsInView As Long)` | [ToleranceTable*](ToleranceTable.md) | Adds an occurrence of the referenced object. |
| `AddByUserSelection(SavedSettings As String)` | [ToleranceTable*](ToleranceTable.md) | Adds an occurrence of the referenced object. |
