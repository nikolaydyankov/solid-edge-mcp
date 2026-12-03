<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEIGLDisplayEvents

## ISEIGLDisplayEvents

*interface* · `{177AFED7-CBF3-11D2-9230-00C04F79BE98}`

Represents a collection of GLDisplay events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeginDisplay()` | `void` | Occurs before Solid Edge display begins. |
| `EndDisplay()` | `void` | Occurs after Solid Edge displays ends. |
| `BeginIGLMainDisplay(pUnknownIGL As IUnknown)` | `void` | Occurs before the main display to enable GL-based clients to support underlay. |
| `EndIGLMainDisplay(pUnknownIGL As IUnknown)` | `void` | Occurs after the main display to enable GL-based clients to support overlay. |
