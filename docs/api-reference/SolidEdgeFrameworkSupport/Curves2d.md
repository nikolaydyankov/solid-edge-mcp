<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Curves2d

## Curves2d

*dispinterface* · hidden · `{EF0154A0-53E5-11CE-BD99-08003671F901}`

A collection of Curve2d objects.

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
| `Item(Index As Variant)` | [Curve2d*](Curve2d.md) | The items in a collection. |
| `AddByPoints(PointCount As Long, Points As SAFEARRAY(Double)*, [FitType As Variant], [Closed As Variant])` | [Curve2d*](Curve2d.md) | Creates the referenced object by specifying a set of points. |
