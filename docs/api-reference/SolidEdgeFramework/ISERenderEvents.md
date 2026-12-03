<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISERenderEvents

## ISERenderEvents

*interface* · `{1776F00D-CBF3-11D2-9230-00C04F79BE98}`

Represents a collection of rendering events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `PreRender(pDevice As IUnknown, pScene As IUnknown)` | `void` | Occurs before the main display to support plugin renderers. |
| `Render(pDevice As IUnknown, pScene As IUnknown, pProgress As IUnknown)` | `void` | Occurs in lieu of the main display to support plugin renderers. |
| `PostRender(pDevice As IUnknown, pScene As IUnknown)` | `void` | Occurs after the main display to support plugin renderers. |
