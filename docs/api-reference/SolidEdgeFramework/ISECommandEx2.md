<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISECommandEx2

## ISECommandEx2

*interface* · inherits [ISECommandEx](ISECommandEx.md) · `{7C4AEEEB-93B0-48F4-B81D-07713327A293}`

Provides interfaces for Visual Basic users to capture user input to process Solid Edge events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeginTransparentUndoTransaction(TransactionName As String)` | `void` | Begins a transparent undo transaction while ending any current undo transaction. Transparent transactions do not appear in the undo control. |
| `EndUndoTransaction()` | `void` | Ends or cancels the current undo transaction. |
