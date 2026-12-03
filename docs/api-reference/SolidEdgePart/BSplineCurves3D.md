<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BSplineCurves3D

## BSplineCurves3D

*dispinterface* · `{C74C3100-2540-4D1A-BF04-D310F15F8895}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [BSplineCurve3D*](BSplineCurve3D.md) |  |
| `AddByPoints(ArraySize As Long, Array As SAFEARRAY(Double)*, bCreateClosedCurve As Boolean)` | [BSplineCurve3D*](BSplineCurve3D.md) |  |
| `AddMultiple(NumberOfCurves As Long, p3DCurvesDataArray As SAFEARRAY(Variant)*, bCreateClosedCurve As Boolean, [in,out] arrCurves As SAFEARRAY(Object)*)` | `void` | Creates multiple 3d BSplineCurves. |
