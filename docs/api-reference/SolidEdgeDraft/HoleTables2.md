<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / HoleTables2

## HoleTables2

*dispinterface* · `{7A2AE9ED-5659-4383-9369-A694B90016AE}`

Represents a collection of HoleTable2 objects.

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
| `Item(Index As Variant)` | [HoleTable2*](HoleTable2.md) | The items in a collection. |
| `Add(SavedSettings As String, TableType As HoleTableType)` | [HoleTable2*](HoleTable2.md) | Adds an occurrence of the referenced object. |
