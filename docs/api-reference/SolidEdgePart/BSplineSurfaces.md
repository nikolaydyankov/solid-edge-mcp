<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BSplineSurfaces

## BSplineSurfaces

*dispinterface* · `{13D934AA-3521-4E7A-A425-200176DFEB5C}`

Create a BSpline Surface by poles, weights, knots...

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
| `Item(index As Variant)` | [BSplineSurface*](../SolidEdgeGeometry/BSplineSurface.md) | The items in a collection. |
| `Add(Poles As SAFEARRAY(Double)*, Weights As SAFEARRAY(Double)*, u_knots As SAFEARRAY(Double)*, v_knots As SAFEARRAY(Double)*, u_num_poles As Long, v_num_poles As Long, u_order As Long, v_order As Long, u_periodic As Boolean, v_periodic As Boolean, pos_orient As Long)` | [CopyConstruction*](CopyConstruction.md) | Create a BSpline Surface by poles, weights, knots... |
