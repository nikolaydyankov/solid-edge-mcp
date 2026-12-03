<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDBSplineSurface

## _IDMDBSplineSurface

*interface* · hidden · `{5760C4D0-F6A8-11D0-BC68-0800360D1403}`

Describes the B-Spline surface of the faces of a solid.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `IsPlanar` | `Boolean` | read-only | Returns True if the referenced object is planar. |
| `IsRational` | `Boolean` | read-only | Returns True if the referenced object is rational. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetBSplineInfo([in,out] Order As SAFEARRAY(Long)*, [in,out] NumPoles As SAFEARRAY(Long)*, [in,out] NumKnots As SAFEARRAY(Long)*, [out] Rational As Boolean*, [in,out] Closed As SAFEARRAY(Boolean)*, [in,out] Periodic As SAFEARRAY(Boolean)*, [out] Planar As Boolean*)` | `void` | Returns the overall information related to the referenced B-Spline object. |
| `GetBSplineData(NumPoles As Long, NumKnotsU As Long, NumKnotsV As Long, NumWeights As Long, [in,out] Poles As SAFEARRAY(Double)*, [in,out] KnotsU As SAFEARRAY(Double)*, [in,out] KnotsV As SAFEARRAY(Double)*, [in,out] Weights As SAFEARRAY(Double)*)` | `void` | Returns the poles, weights, and knots that fully define a non-uniform, rational B-Spline object. |
| `GetNumKnots([in,out] NumKnots As SAFEARRAY(Long)*)` | `void` | Returns the number of knots in the referenced object. |
| `GetNumPoles([in,out] NumPoles As SAFEARRAY(Long)*)` | `void` | Returns the number of poles for the referenced object. |
| `GetOrder([in,out] Order As SAFEARRAY(Long)*)` | `void` | Returns the order for the referenced object. |
| `GetIsPeriodic([in,out] Periodic As SAFEARRAY(Boolean)*)` | `void` | Returns True if the referenced object is periodic. |
| `GetIsClosed([in,out] Closed As SAFEARRAY(Boolean)*)` | `void` | Specifies whether or not the referenced curve is closed. |
