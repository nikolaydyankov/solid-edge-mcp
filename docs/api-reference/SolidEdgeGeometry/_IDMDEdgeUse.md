<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDEdgeUse

## _IDMDEdgeUse

*interface* · hidden · `{09FCA07A-DFBF-11D0-A275-080036C5ED02}`

Represents the use of a given Edge in a loop.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Edge` | `Object` | read-only | Returns the Edge object for the referenced EdgeUse object. |
| `IsOpposedToEdge` | `Boolean` | read-only | Specifies whether or not the referenced EdgeUse object is opposed to another edge or not. |
| `IsParamReversed` | `Boolean` | read-only | Returns a Boolean value to specify whether or not the inherent direction of the referenced object is opposed to the flow dicated by the parameterization of the underlying geometry. |
| `Loop` | `Object` | read-only | Represents a closed contour on a given Face. |
| `Geometry` | `Object` | read-only | Returns a 3-D geometry object whose properties and methods can extend to the topology collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Partner` | `Object` | read-only | Returns the partner EdgeUse ojbect. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `IsClosed` | `Boolean` | read-only | Returns a Boolean value to specify whether or not the start and end points of the referenced object are coincident. |
| `Next` | `Object` | read-only | Returns the next EdgeUse object. |
| `Previous` | `Object` | read-only | Returns the previous EdgeUse object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetDerivatives(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] FirstDerv As SAFEARRAY(Double)*, [in,out] SecondDerv As SAFEARRAY(Double)*, [in,out] ThirdDerv As SAFEARRAY(Double)*)` | `void` | Evaluates the derivatives of the referenced curve at the points given by an array of parameters on the curve. |
| `GetRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `GetExactRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the exact range for the referenced object. |
| `GetEndPoints([in,out] StartPoint As SAFEARRAY(Double)*, [in,out] EndPoint As SAFEARRAY(Double)*)` | `void` | Returns the start and end points of the referenced object. |
| `GetParamAtPoint(NumPoints As Long, [in,out] Points As SAFEARRAY(Double)*, [in,out] GuessParams As SAFEARRAY(Double)*, [in,out] MaxDeviations As SAFEARRAY(Double)*, [in,out] Params As SAFEARRAY(Double)*, [in,out] Flags As SAFEARRAY(Long)*)` | `void` | Computes the parameter on the curve that corresponds to a given array of world space points in the coordinate system lying near the curve. |
| `GetParamExtents([out] MinParam As Double*, [out] MaxParam As Double*)` | `void` | Returns the parametric extents of the curve. |
| `GetPointAtParam(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Points As SAFEARRAY(Double)*)` | `void` | Computes the corresponding model space points in the local coordinate system, given an array of parameters on the curve. |
| `GetTangent(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Tangents As SAFEARRAY(Double)*)` | `void` | Computes the unit-vector tangent at each of the points, given an array of parameter values on the curve. |
| `GetParamAtPointEx(NumPoints As Long, [in,out] Points As SAFEARRAY(Double)*, [in,out] Params As SAFEARRAY(Double)*, [GuessParams As Variant], [[in,out] MaxDeviations As Variant*], [[in,out] Flags As Variant*])` | `void` | Computes the parameter on the curve that corresponds to a given array of world space points in the coordinate system lying near the curve. |
