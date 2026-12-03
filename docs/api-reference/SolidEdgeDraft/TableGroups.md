<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / TableGroups

## TableGroups

*dispinterface* · `{E9C25E3B-04BC-403F-9E59-DD72730807BF}`

A collection of Group objects.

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
| `Item(Index As Variant)` | [TableGroup*](TableGroup.md) | The items in a collection. |
| `Add()` | [TableGroup*](TableGroup.md) | Adds an occurrence of the referenced object. |
