<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEBendTableEvents

## ISEBendTableEvents

*interface* · `{A38BC1F3-4AEE-4733-9046-C7E6FD9F67F0}`

Fires Bend Table events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BendTableStart()` | `void` | Occurs before creation. |
| `BendTableEnd()` | `void` | Occurs before termination. |
| `BendSelect(BendIndex As Long, ColumnId As Long)` | `void` | Occurs when a row (bend) is selected. |
| `BendUserDataChanged(BendIndex As Long, ColumnId As Long)` | `void` | Occurs after a user-defined cell is modified. |
