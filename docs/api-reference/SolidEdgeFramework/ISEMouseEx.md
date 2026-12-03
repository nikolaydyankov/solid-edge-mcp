<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEMouseEx

## ISEMouseEx

*interface* · inherits [ISEMouse](ISEMouse.md) · `{C3E5510F-72AA-11D3-A3E3-0004AC969A5D}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `InterDocumentLocate` | `Boolean` | read/write | Specifies whether to locate keypoints or other objects in documents other than the active document. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `PointOnGraphic([out] PointOnGraphicFlag As Long*, [out] PointOnGraphic_X As Double*, [out] PointOnGraphic_Y As Double*, [out] PointOnGraphic_Z As Double*)` | `void` | Returns the actual point on the element returned from a locate operation. |
