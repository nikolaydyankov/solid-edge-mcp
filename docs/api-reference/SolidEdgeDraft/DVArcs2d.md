<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DVArcs2d

## DVArcs2d

*dispinterface* · `{BBBEB3DC-30E9-11D4-AB5D-00C04F72E275}`

A collection of DVArc2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [DVArc2d*](DVArc2d.md) | The items in a collection. |
| `ItemEx(Index As Variant)` | [DVArc2d*](DVArc2d.md) | The items in a collection filled by ResetCollectionAndGetCount API. |
| `ResetCollectionAndGetCount()` | `Long` | Reset the collection and returns the number of objects in the referenced collection. |
