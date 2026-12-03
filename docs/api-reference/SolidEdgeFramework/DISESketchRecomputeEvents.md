<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DISESketchRecomputeEvents

## DISESketchRecomputeEvents

*dispinterface* · `{270F89D0-0824-4AAD-932F-52EAA954F81E}`

Fires Sketch recompute events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeforeRecompute(Sketch As Object)` | `void` | Occurs before the specified sketch recomputes. |
| `AfterRecompute(Sketch As Object)` | `void` | Occurs after the specified sketch recomputes. |
| `AfterSketchIsModified(ModifySkFlag As SeModifySketchFlag, Entity As Object, Sketch As Object)` | `void` | Occurs after a specified sketch is Modified. |
| `BeforeSketchIsDeleted()` | `void` | Occurs before a specified sketch is deleted. |
