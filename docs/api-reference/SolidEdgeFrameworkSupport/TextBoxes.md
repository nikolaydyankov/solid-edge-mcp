<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / TextBoxes

## TextBoxes

*dispinterface* · `{047CB8B0-AB10-11CE-A8B9-080036373002}`

A collection of TextBox objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [TextBox*](TextBox.md) | The items in a collection. |
| `AddByTwoPoints(x1 As Double, y1 As Double, z1 As Double, x2 As Double, y2 As Double, z2 As Double)` | [TextBox*](TextBox.md) | Creates a text box by specifying the diagonal points of the text box. |
| `Add(x1 As Double, y1 As Double, z1 As Double)` | [TextBox*](TextBox.md) | Adds an occurrence of the referenced object. |
| `AddByHtWdAng(x1 As Double, y1 As Double, z1 As Double, ht As Double, wd As Double, ang As Double)` | [TextBox*](TextBox.md) | Creates a text box by specifying the origin, height, width, and angle. |
| `AddWatermark(x1 As Double, y1 As Double, z1 As Double)` | [TextBox*](TextBox.md) | Create a textbox with watermark property |
| `AddPMITextBox(unkPlane As IUnknown, x1 As Double, y1 As Double, z1 As Double)` | [TextBox*](TextBox.md) | Creates a 3D text box |
