<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ModelMembers

## ModelMembers

*dispinterface* · `{E3CA5EF6-163D-11D4-AB46-00C04F72E275}`

Represents a collecion of ModelMember objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [ModelMember*](ModelMember.md) | The items in a collection. |
