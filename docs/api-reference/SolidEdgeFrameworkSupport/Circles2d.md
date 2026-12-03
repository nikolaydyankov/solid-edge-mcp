<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Circles2d

## Circles2d

*dispinterface* · `{6C00FD10-0513-11CE-976E-08003601E26D}`

A collection of Circle2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Circle2d*](Circle2d.md) | The items in a collection. |
| `AddByCenterRadius(x As Double, y As Double, Radius As Double)` | [Circle2d*](Circle2d.md) | Uses a center point and radius to create a Circle2d object. |
| `AddBy3Points(x1 As Double, y1 As Double, x2 As Double, y2 As Double, x3 As Double, y3 As Double)` | [Circle2d*](Circle2d.md) | Creates a Circle2d object from three nonlinear points that define the circle's circumference. |
