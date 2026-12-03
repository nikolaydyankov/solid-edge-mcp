<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / SheetGroups

## SheetGroups

*dispinterface* · `{C8D3C856-0F7D-4375-9002-671EE363082A}`

A collection of sheet groups.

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
| `Item(Index As Variant)` | [SheetGroup*](SheetGroup.md) | The items in a collection. |
