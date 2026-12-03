<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / HTHoles

## HTHoles

*dispinterface* · `{4CCC6306-EE3B-11D4-A556-0004AC9695CB}`

Represents a collection of HTHole objects.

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
| `Item(Index As Variant)` | [HTHole*](HTHole.md) | The items in a collection. |
