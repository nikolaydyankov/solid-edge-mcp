<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DISEBendTableEvents

## DISEBendTableEvents

*dispinterface* · `{52233663-75C7-41EC-893C-9E600130D9BC}`

Fires Bend Table events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BendTableStart()` | `void` | Occurs before creation. |
| `BendTableEnd()` | `void` | Occurs before termination. |
| `BendSelect(BendIndex As Long, ColumnId As Long)` | `void` | Occurs when a row (bend) is selected. |
| `BendUserDataChanged(BendIndex As Long, ColumnId As Long)` | `void` | Occurs after a user-defined cell is modified. |
