<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDCurveBody

## _IDMDCurveBody

*interface* · hidden · `{C32A4770-8C85-11D3-9737-0060973828B5}`

Represents an instance of a construction surface.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `CurvePaths` | [CurvePaths](CurvePaths.md) | read-only | Returns the CurvePaths object for the referenced CurveBody object. |
| `Curves` | [Curves](Curves.md) | read-only | Returns the Curves object for the referenced CurveBody or CurvePath object. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `HasArea` | `Boolean` | read-only | Specifies whether or not the referenced CurveBody object encloses an area. |
| `Area` | `Double` | read-only | Returns the area of the referenced object. |
| `GeometryForm` | `Long` | read-only | Specifies the geometry form of the referenced object. |
| `UpdatesCounter` | `Long` | read-only | Returns the number of times the referenced object has been modified. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Specifies the type of the object being referenced. |
| `CurveVertices` | [CurveVertices](CurveVertices.md) | read-only | Returns the vertices on the curve body. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `GetExactRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the exact range for the referenced object. |
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
