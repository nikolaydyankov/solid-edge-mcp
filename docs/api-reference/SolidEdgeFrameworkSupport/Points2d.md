<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Points2d

## Points2d

*dispinterface* · `{E25B3400-06B0-11CE-976E-08003601E26D}`

A collection of Point2d objects.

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
| `Item(Index As Variant)` | [Point2d*](Point2d.md) | The items in a collection. |
| `Add(x As Double, y As Double)` | [Point2d*](Point2d.md) | Adds an occurrence of the referenced object. |
