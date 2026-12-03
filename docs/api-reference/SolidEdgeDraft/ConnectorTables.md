<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ConnectorTables

## ConnectorTables

*dispinterface* · `{1DB3F5F4-7A93-4706-81EF-75892E647A39}`

Represents a collection of ConnectorTable objects.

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
| `Item(Index As Variant)` | [ConnectorTable*](ConnectorTable.md) | The items in a collection. |
| `Add(DrawingView As DrawingView*, SavedSettings As String, AutoBalloon As Long, CreateConnectorTable As Long)` | [ConnectorTable*](ConnectorTable.md) | Adds an occurrence of the referenced object. |
