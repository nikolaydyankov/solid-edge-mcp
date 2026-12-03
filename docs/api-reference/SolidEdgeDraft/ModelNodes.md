<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ModelNodes

## ModelNodes

*dispinterface* · `{50E8A416-2A6D-11D4-A4C3-0004AC9695CB}`

Represents a collection of ModelNode objects.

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
| `Item(Index As Variant)` | [ModelNode*](ModelNode.md) | The items in a collection. |
