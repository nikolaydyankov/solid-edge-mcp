<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / _IDVEllipArcs2dAuto

## _IDVEllipArcs2dAuto

*interface* · hidden · `{74A4FF00-30AE-11D4-AB5D-00C04F72E275}`

A collection of DVEllipticalArc2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [DVEllipticalArc2d](DVEllipticalArc2d.md) | The items in a collection. |
| `ItemEx(Index As Variant)` | [DVEllipticalArc2d](DVEllipticalArc2d.md) | The items in a collection filled by ResetCollectionAndGetCount API. |
| `ResetCollectionAndGetCount()` | `Long` | Reset the collection and returns the number of objects in the referenced collection. |
