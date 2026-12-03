<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAssemblyRecomputeEvents

## ISEAssemblyRecomputeEvents

*interface* · `{F865F7BD-8D49-11D3-A3E6-0004AC969A5D}`

Represents a collection of assembly recompute events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeforeRecompute(theDocument As Object)` | `void` | Occurs before the associated model is recomputed. |
| `AfterRecompute(theDocument As Object)` | `void` | Occurs after the model is recomputed. |
| `AfterAdd(theDocument As Object, Object As Object, Type As ObjectType)` | `void` | Occurs after an item is added to either the Occurrences collection or the Relations3d collection. |
| `BeforeDelete(theDocument As Object, Object As Object, Type As ObjectType)` | `void` | Occurs when an item is about to be deleted from either the Occurrences collection or the Relations3d collection. |
| `AfterModify(theDocument As Object, Object As Object, Type As ObjectType, ModifyType As seAssemblyEventConstants)` | `void` | Occurs after an occurrence in the assembly is moved. |
