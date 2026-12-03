<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISESketchRecomputeEvents

## ISESketchRecomputeEvents

*interface* · `{AF423276-017D-4DF6-AC19-516F6DBA0642}`

Fires Sketch recompute events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeforeRecompute(Sketch As Object)` | `void` | Occurs before the specified sketch recomputes. |
| `AfterRecompute(Sketch As Object)` | `void` | Occurs after the specified sketch recomputes. |
| `AfterSketchIsModified(ModifySkFlag As SeModifySketchFlag, Entity As Object, Sketch As Object)` | `void` | Occurs after a specified sketch is Modified. |
| `BeforeSketchIsDeleted()` | `void` | Occurs before a specified sketch is deleted. |
