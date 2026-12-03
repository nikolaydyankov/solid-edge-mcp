<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / _IBspCurves2dAuto

## _IBspCurves2dAuto

*interface* · hidden · `{2B32CC40-06A9-11CE-976E-08003601E26D}`

A collection of BSplineCurve2d objects.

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
| `Item(Index As Variant)` | [BSplineCurve2d](BSplineCurve2d.md) | The items in a collection. |
| `AddByPoints(Order As Long, ArraySize As Long, Array As SAFEARRAY(Double)*)` | [BSplineCurve2d](BSplineCurve2d.md) | Creates the referenced object by specifying a set of points. |
| `Add(Degree As Long, NumberOfPoles As Long, Poles As SAFEARRAY(Double)*, Knots As SAFEARRAY(Double)*, [Weights As Variant])` | [BSplineCurve2d](BSplineCurve2d.md) |  |
| `AddByPointsWithCloseOption(Order As Long, ArraySize As Long, Array As SAFEARRAY(Double)*, bCreateTangentiallyClosedCurve As Boolean)` | [BSplineCurve2d](BSplineCurve2d.md) | Same as AddByPoints with a new option to create tangentially closed curve. |
