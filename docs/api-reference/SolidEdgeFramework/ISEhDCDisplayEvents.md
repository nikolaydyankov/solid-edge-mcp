<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEhDCDisplayEvents

## ISEhDCDisplayEvents

*interface* · `{791849E1-A4AA-11D1-AECC-08003616CE02}`

Fires display events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeginDisplay()` | `void` | Occurs before Solid Edge display begins. |
| `EndDisplay()` | `void` | Occurs after Solid Edge displays ends. |
| `BeginhDCMainDisplay(hDC As Long, ModelToDC As Double*, Rect As Long*)` | `void` | Occurs before the main display to enable HDC-based clients to support underlay. |
| `EndhDCMainDisplay(hDC As Long, ModelToDC As Double*, Rect As Long*)` | `void` | Occurs after the main display to enable HDC-based clients to support overlay. |
