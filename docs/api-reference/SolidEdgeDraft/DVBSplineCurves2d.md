<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DVBSplineCurves2d

## DVBSplineCurves2d

*dispinterface* · `{DA3EE93A-30E9-11D4-AB5D-00C04F72E275}`

A collection of BSplineCurve2d objects.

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
| `Item(Index As Variant)` | [DVBSplineCurve2d*](DVBSplineCurve2d.md) | The items in a collection. |
| `ItemEx(Index As Variant)` | [DVBSplineCurve2d*](DVBSplineCurve2d.md) | The items in a collection filled by ResetCollectionAndGetCount API. |
| `ResetCollectionAndGetCount()` | `Long` | Reset the collection and returns the number of objects in the referenced collection. |
