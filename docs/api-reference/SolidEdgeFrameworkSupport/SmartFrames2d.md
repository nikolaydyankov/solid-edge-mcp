<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / SmartFrames2d

## SmartFrames2d

*dispinterface* · `{4EDEAF00-7C28-11CE-A80E-08003601DADA}`

A collection of SmartFrame2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [SmartFrame2d*](SmartFrame2d.md) | The items in a collection. |
| `AddBy2Points(StyleName As String, x1 As Double, y1 As Double, x2 As Double, y2 As Double)` | [SmartFrame2d*](SmartFrame2d.md) | Creates a text box by specifying the diagonal points of the text box. |
| `AddByOrigin(StyleName As String, x1 As Double, y1 As Double, top As Double, bottom As Double, left As Double, right As Double)` | [SmartFrame2d*](SmartFrame2d.md) | Adds a SmartFrame2d object by specifying the origin and frame cropping distances. |
