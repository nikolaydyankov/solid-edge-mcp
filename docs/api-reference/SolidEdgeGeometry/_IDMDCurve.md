<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDCurve

## _IDMDCurve

*interface* · hidden · `{C32A4774-8C85-11D3-9737-0060973828B5}`

Represents an occurrence of a curve topological entity.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `CurvePath` | [CurvePath](CurvePath.md) | read-only | Returns the CurvePath object associated with the referenced Curve object. |
| `CurveBody` | [CurveBody](CurveBody.md) | read-only | Returns the CurveBody object associated with the referenced Curve, CurvePath, or Profile object. |
| `IsParamReversed` | `Boolean` | read-only | Returns a Boolean value to specify whether or not the inherent direction of the referenced object is opposed to the flow dicated by the parameterization of the underlying geometry. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Specifies the type of the object being referenced. |
| `Continuity` | `Long` | read-only | Returns the continuity of the referenced object. |
| `GeometryForm` | `Long` | read-only | Specifies the geometry form of the referenced object. |
| `UpdatesCounter` | `Long` | read-only | Returns the number of times the referenced object has been modified. |
| `Geometry` | `Object` | read-only | Returns a 3-D geometry object whose properties and methods can extend to the topology collection. |
| `CurveVertices` | [CurveVertices](CurveVertices.md) | read-only | Returns vertices on a curve. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `GetExactRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the exact range for the referenced object. |
| `GetEndPoints([in,out] StartPoint As SAFEARRAY(Double)*, [in,out] EndPoint As SAFEARRAY(Double)*)` | `void` | Returns the start and end points of the referenced object. |
| `GetParamExtents([out] MinParam As Double*, [out] MaxParam As Double*)` | `void` | Returns the parametric extents of the curve. |
| `GetParamAtPoint(NumPoints As Long, [in,out] Points As SAFEARRAY(Double)*, [in,out] GuessParams As SAFEARRAY(Double)*, [in,out] MaxDeviations As SAFEARRAY(Double)*, [in,out] Params As SAFEARRAY(Double)*, [in,out] Flags As SAFEARRAY(Long)*)` | `void` | Computes the parameter on the curve that corresponds to a given array of world space points in the coordinate system lying near the curve. |
| `GetPointAtParam(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Points As SAFEARRAY(Double)*)` | `void` | Computes the corresponding model space points in the local coordinate system, given an array of parameters on the curve. |
| `GetTangent(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Tangents As SAFEARRAY(Double)*)` | `void` | Computes the unit-vector tangent at each of the points, given an array of parameter values on the curve. |
| `GetCurvature(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Directions As SAFEARRAY(Double)*, [in,out] Curvatures As SAFEARRAY(Double)*)` | `void` | Computes the curvature of the referenced edge at a specified point. |
| `GetDerivatives(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] FirstDerv As SAFEARRAY(Double)*, [in,out] SecondDerv As SAFEARRAY(Double)*, [in,out] ThirdDerv As SAFEARRAY(Double)*)` | `void` | Evaluates the derivatives of the referenced curve at the points given by an array of parameters on the curve. |
| `GetParamAtLength(FromParam As Double, Length As Double, [out] Param As Double*)` | `void` | Returns a parameter at a given length, measured along the curve, starting from a given parameter. |
| `GetLengthAtParam(FromParam As Double, ToParam As Double, [out] Length As Double*)` | `void` | Returns the length, measured along the curve, from one given parameter to another. |
| `GetParamAnomaly([in,out] Periodicity As SAFEARRAY(Double)*, [out] Singular As Boolean*)` | `void` | Returns information that indicates any parametric spaces with periodicity that might exist on a referenced edge. |
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
| `GetParamAtPointEx(NumPoints As Long, [in,out] Points As SAFEARRAY(Double)*, [in,out] Params As SAFEARRAY(Double)*, [GuessParams As Variant], [[in,out] MaxDeviations As Variant*], [[in,out] Flags As Variant*])` | `void` | Computes the parameter on the curve that corresponds to a given array of world space points in the coordinate system lying near the curve. |
