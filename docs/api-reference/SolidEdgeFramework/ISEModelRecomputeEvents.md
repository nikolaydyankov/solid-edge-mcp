<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEModelRecomputeEvents

## ISEModelRecomputeEvents

*interface* · `{6A89DFD1-9E7D-11D1-AECC-08003616CE02}`

Fires model recompute events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeforeRecompute()` | `void` | Occurs before the associated model recomputes. |
| `AfterFeatureIsAdded(AddFlag As SeFeatureAddFlag, Feature As Object)` | `void` | Occurs after a specified feature is added. |
| `BeforeFeatureIsDeleted(DeleteFlag As SeFeatureDeleteFlag, Feature As Object)` | `void` | Occurs when a specified feature is deleted. |
| `AfterFeatureIsModified(ModifyFlag As SeFeatureModifyFlag, Feature As Object)` | `void` | Occurs after a specified feature is modified. |
| `AfterRecompute()` | `void` | Occurs after the model recomputes. |
| `BeforeModelIsDeleted(Model As Object)` | `void` | Occurs before a specified model is deleted. |
