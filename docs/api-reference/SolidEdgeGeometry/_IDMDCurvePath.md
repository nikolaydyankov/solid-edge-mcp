<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDCurvePath

## _IDMDCurvePath

*interface* · hidden · `{C32A4772-8C85-11D3-9737-0060973828B5}`

Represents an occurrence of a collection of curves presented in sequential order.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Curves` | [Curves](Curves.md) | read-only | Returns the Curves object for the referenced CurveBody or CurvePath object. |
| `CurveBody` | [CurveBody](CurveBody.md) | read-only | Returns the CurveBody object associated with the referenced Curve, CurvePath, or Profile object. |
| `IsClosed` | `Boolean` | read-only | Returns a Boolean value to specify whether or not the start and end points of the referenced object are coincident. |
| `IsVoid` | `Boolean` | read-only | Specifies whether or not the referenced Shell encloses material. |
| `IsPlanar` | `Boolean` | read-only | Returns True if the referenced object is planar. |
| `IsPointInside(Point As SAFEARRAY(Double)*)` | `Boolean` | read-only | Returns True if the specified point is unambiguously inside the volume enclosed by the referenced object. |
| `Area` | `Double` | read-only | Returns the area of the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `GetExactRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the exact range for the referenced object. |
