<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Arcs2d

## Arcs2d

*dispinterface* · `{DC912D30-0056-11CE-976E-08003601E26D}`

A collection of Arc2d objects.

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
| `Item(Index As Variant)` | [Arc2d*](Arc2d.md) | The items in a collection. |
| `AddByStartAlongEnd(xStart As Double, yStart As Double, xAlong As Double, yAlong As Double, xEnd As Double, yEnd As Double)` | [Arc2d*](Arc2d.md) | Creates an Arc2d object by three points:  the start point, a point along the arc, and the end point. |
| `AddByCenterStartEnd(xCenter As Double, yCenter As Double, xStart As Double, yStart As Double, xEnd As Double, yEnd As Double)` | [Arc2d*](Arc2d.md) | Creates an Arc2d object by three points:  the center point, the start point, and the end point. |
| `AddAsFillet(Obj1 As Object, Obj2 As Object, Radius As Double, xDirection As Double, yDirection As Double)` | [Arc2d*](Arc2d.md) | Creates an Arc2d object that connects to two intersecting graphics objects. |
| `AddAsFilletNoTrim(Obj1 As Object, Obj2 As Object, Radius As Double, xDirection As Double, yDirection As Double)` | [Arc2d*](Arc2d.md) | Creates an Arc2d object that connects to two intersecting graphics objects. |
