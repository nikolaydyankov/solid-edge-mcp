<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Conics2d

## Conics2d

*dispinterface* · `{0DB65788-1A71-43EA-8867-8B18B8FF7909}`

A collection of Conic2d objects.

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
| `Item(Index As Variant)` | [Conic2d*](Conic2d.md) | The items in a collection. |
| `AddByThreePointsAndRhoValue(xStart As Double, yStart As Double, xEnd As Double, yEnd As Double, xControl As Double, yControl As Double, RhoValue As Double)` | [Conic2d*](Conic2d.md) | Creates a Conic2d object by three points:  the start point, end point, control point and rho value. |
