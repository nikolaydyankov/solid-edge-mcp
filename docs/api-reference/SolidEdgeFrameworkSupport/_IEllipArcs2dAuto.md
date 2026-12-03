<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / _IEllipArcs2dAuto

## _IEllipArcs2dAuto

*interface* · hidden · `{9A52A510-1D6D-11CE-976E-08003601E26D}`

A collection of EllipticalArc2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [EllipticalArc2d](EllipticalArc2d.md) | The items in a collection. |
| `AddByCenter(xCenter As Double, yCenter As Double, xMajorAxis As Double, yMajorAxis As Double, Ratio As Double, Orientation As Geom2dOrientationConstants, StartAngle As Double, EndAngle As Double)` | [EllipticalArc2d](EllipticalArc2d.md) | Uses a center point to create a CenterMark, Ellipse2d, or EllipticalArc2d object. |
| `AddByStartEndEllipse(StartAngle As Double, EndAngle As Double, Ellipse As Ellipse2d*)` | [EllipticalArc2d](EllipticalArc2d.md) | Creates an EllipticalArc2d object based on an existing Ellipse object and bounded by a start angle and end angle. |
