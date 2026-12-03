<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Boundaries2d

## Boundaries2d

*dispinterface* · `{94C958B2-CEE5-11CE-A9AF-08003601B487}`

A collection of Boundary2d objects.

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
| `Item(Index As Variant)` | [Boundary2d*](Boundary2d.md) | The items in a collection. |
| `AddByObjects(ObjectCount As Long, Objects As SAFEARRAY(Object)*, xFlood As Double, yFlood As Double)` | [Boundary2d*](Boundary2d.md) | For Boundary2d objects, create an object that fills a region defined by the flood point and specified geometric objects.  For ComplexString2d objects, creates an object from an array of end-connected graphic objects. |
| `AddByPoints(PointCount As Long, Points As SAFEARRAY(Double)*)` | [Boundary2d*](Boundary2d.md) | Creates the referenced object by specifying a set of points. |
