<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDParamBSplineCurve

## _IDMDParamBSplineCurve

*interface* · hidden · `{93FFCE31-F84A-11D0-97BC-080036947803}`

Describes the 2-D B-Spline curve.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `IsRational` | `Boolean` | read-only | Returns True if the referenced object is rational. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetBSpline2dData(NumPoles As Long, NumKnots As Long, NumWeights As Long, [in,out] Poles As SAFEARRAY(Double)*, [in,out] Knots As SAFEARRAY(Double)*, [in,out] Weights As SAFEARRAY(Double)*)` | `void` | Returns the poles, weights, and knots that fully define a non-uniform, rational B-Spline object. |
| `GetBSpline2dInfo([out] Order As Long*, [out] NumPoles As Long*, [out] NumKnots As Long*, [out] Rational As Boolean*, [out] Closed As Boolean*, [out] Periodic As Boolean*)` | `void` | Returns overall information related to the referenced B-Spline object. |
| `GetIsClosed()` | `Boolean` | Specifies whether or not the referenced curve is closed. |
| `GetNumKnots()` | `Long` | Returns the number of knots in the referenced object. |
| `GetNumPoles()` | `Long` | Returns the number of poles for the referenced object. |
| `GetOrder()` | `Long` | Returns the order for the referenced object. |
| `GetIsPeriodic()` | `Boolean` | Returns True if the referenced object is periodic. |
