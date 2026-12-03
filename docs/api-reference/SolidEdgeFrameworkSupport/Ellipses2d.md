<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Ellipses2d

## Ellipses2d

*dispinterface* · `{12CDA270-FB0D-11CD-976E-08003601E26D}`

A collection of Ellipse2d objects.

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
| `Item(Index As Variant)` | [Ellipse2d*](Ellipse2d.md) | The items in a collection. |
| `AddByCenter(xCenter As Double, yCenter As Double, xMajor As Double, yMajor As Double, Ratio As Double, Orientation As Geom2dOrientationConstants)` | [Ellipse2d*](Ellipse2d.md) | Uses a center point to create a CenterMark, Ellipse2d, or EllipticalArc2d object. |
