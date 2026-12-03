<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / LineStrings2d

## LineStrings2d

*dispinterface* · `{34DC85D0-3EA7-11CE-B0B9-08003601EBE2}`

A collection of LineString2d objects.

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
| `Item(Index As Variant)` | [LineString2d*](LineString2d.md) | The items in a collection. |
| `AddByPoints(PointCount As Long, Points As SAFEARRAY(Double)*)` | [LineString2d*](LineString2d.md) | Creates the referenced object by specifying a set of points. |
