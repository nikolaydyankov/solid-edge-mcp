<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / AreaProperties

## AreaProperties

*dispinterface* · `{29331BFD-B0F6-4648-B0B6-31A1EA34EF89}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `AreaFillStyle` | [FillStyle*](../SolidEdgeFramework/FillStyle.md) | read/write |  |
| `AxesStyle` | [DimStyle*](DimStyle.md) | read-only |  |
| `AxesLabelStyle` | [DimStyle*](DimStyle.md) | read-only |  |
| `Layer` | `String` | read/write |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Index` | `Long` | read-only |  |
| `Name([Recurse As Variant])` | `String` | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Type` | `Long` | read-only |  |
| `Key([Recurse As Variant])` | `String` | read-only |  |
| `Document` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Copy()` | `void` |  |
| `Cut()` | `void` |  |
| `Delete()` | `void` |  |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` |  |
| `Scale(Factor As Double)` | `void` |  |
| `Rotate(Angle As Double, x As Double, y As Double)` | `void` |  |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` |  |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` | `Object` |  |
| `Mirror(x1 As Double, y1 As Double, x2 As Double, y2 As Double, [BooleanCopyFlag As Variant])` | `Object` |  |
| `BringToFront()` | `void` |  |
| `BringForward()` | `void` |  |
| `SendToBack()` | `void` |  |
| `SendBackward()` | `void` |  |
| `GetAreaProperties([out] dArea As Double*, [out] dAreaCenterX As Double*, [out] dAreaCenterY As Double*, [out] dMIX As Double*, [out] dMIY As Double*, [out] dMIXY As Double*, [out] dPrincipalMIX As Double*, [out] dPrincipalMIY As Double*, [out] dAngleOfOrientation As Double*, [out] dPrincipalXX As Double*, [out] dPrincipalXY As Double*, [out] dPrincipalYX As Double*, [out] dPrincipalYY As Double*, [out] dPerimeter As Double*)` | `void` |  |
| `SetAxesLength(bPrincipalAxes As Boolean, dLength As Double)` | `void` |  |
| `ShowAxes(bPrincipalAxes As Boolean, bShow As Boolean)` | `void` |  |
| `AddBoundaries(ParentBoundariesCount As Long, ParentBoundaries As SAFEARRAY(Object)*, xFloodPoint As Double, yFloodPoint As Double)` | `void` |  |
| `SetAxesLabels(ModelXAxesLabel As String, ModelYAxesLabel As String, PrincipalXAxesLabel As String, PrincipalYAxesLabel As String)` | `void` |  |
