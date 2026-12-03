<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / BreakLinePairs

## BreakLinePairs

*dispinterface* · `{CA10E8FF-87B4-4B29-B116-629F79C7C53E}`

Break Line Pairs Collection

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | `Object` | read-only |  |
| `Count` | `Long` | read-only |  |
| `Parent` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [BreakLinePair*](BreakLinePair.md) |  |
| `Add(BreakLinePairDir As BreakLinePairDirConstants, xy1 As Double, xy2 As Double, AddRecursivelyToInheritedViews As Boolean)` | [BreakLinePair*](BreakLinePair.md) | If the argument AddRecursivelyToInheritedViews is TRUE, then the break line pair will be placed on all derived views. |
| `AddWithBreakAxis(BreakLinePairDir As BreakLinePairDirConstants, BreakLinePairOrient As BreakLinePairOrientConstants, xy1 As Double, xy2 As Double)` | [BreakLinePair*](BreakLinePair.md) | Add break line pair with explicit break axis. |
