<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDEdge

## _IDMDEdge

*interface* · hidden · `{09FCA074-DFBF-11D0-A275-080036C5ED02}`

Represents the elemental piece of the 3-D geometry information for the boundaries of a Face.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `EndVertex` | `Object` | read-only | Returns the Vertex object that occurs at the end of the referenced Edge. |
| `Geometry` | `Object` | read-only | Returns a 3-D geometry object whose properties and methods can extend to the topology collection. |
| `IsParamReversed` | `Boolean` | read-only | Returns a Boolean value to specify whether or not the inherent direction of the referenced object is opposed to the flow dicated by the parameterization of the underlying geometry. |
| `IsClosed` | `Boolean` | read-only | Returns a Boolean value to specify whether or not the start and end points of the referenced object are coincident. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `StartVertex` | `Object` | read-only | Returns the Vertex object that occurs at the start of the referenced Edge. |
| `StrokeCount(Tolerance As Double)` | `Long` | read-only | Returns the number of strokes on the referenced Edge. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `Continuity` | `Long` | read-only | Returns the continuity of the referenced object. |
| `GeometryForm` | `Long` | read-only | Specifies the geometry form of the referenced object. |
| `UpdatesCounter` | `Long` | read-only | Returns the number of times the referenced object has been modified. |
| `ID` | `Int` | read-only | Returns the Parasolid ID of the Edge. |
| `Tag` | `Int` | read-only | Returns the Parasolid Tag of the Edge. |
| `Body` | `Object` | read-only | Returns the Body of the Edge. |
| `Shells` | `Object` | read-only | Returns the shells that are bounded by the current edge. |
| `Document` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetEdgeUses([out] NumEdgeUses As Long*, [in,out] EdgeUses As SAFEARRAY(Object)*)` | `void` | Returns the EdgeUses of the referenced Edge. |
| `GetFaces([out] NumFaces As Long*, [in,out] Faces As SAFEARRAY(Object)*)` | `void` | Returns the faces that are bounded by the current edge. |
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
| `GetStrokeData(Tolerance As Double, [out] StrokeCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [in,out] Params As SAFEARRAY(Double)*)` | `void` | Returns information on the strokes on the referenced Edge. |
| `GetCurvature(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Directions As SAFEARRAY(Double)*, [in,out] Curvatures As SAFEARRAY(Double)*)` | `void` | Computes the curvature of the referenced edge at a specified point. |
| `GetDerivatives(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] FirstDerv As SAFEARRAY(Double)*, [in,out] SecondDerv As SAFEARRAY(Double)*, [in,out] ThirdDerv As SAFEARRAY(Double)*)` | `void` | Evaluates the derivatives of the referenced curve at the points given by an array of parameters on the curve. |
| `GetRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `GetExactRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the exact range for the referenced object. |
| `GetEndPoints([in,out] StartPoint As SAFEARRAY(Double)*, [in,out] EndPoint As SAFEARRAY(Double)*)` | `void` | Returns the start and end points of the referenced object. |
| `GetLengthAtParam(FromParam As Double, ToParam As Double, [out] Length As Double*)` | `void` | Returns the length, measured along the curve, from one given parameter to another. |
| `GetParamAnomaly([in,out] Periodicity As SAFEARRAY(Double)*, [out] Singular As Boolean*)` | `void` | Returns information that indicates any parametric spaces with periodicity that might exist on a referenced edge. |
| `GetParamAtPoint(NumPoints As Long, [in,out] Points As SAFEARRAY(Double)*, [in,out] GuessParams As SAFEARRAY(Double)*, [in,out] MaxDeviations As SAFEARRAY(Double)*, [in,out] Params As SAFEARRAY(Double)*, [in,out] Flags As SAFEARRAY(Long)*)` | `void` | Computes the parameter on the curve that corresponds to a given array of world space points in the coordinate system lying near the curve. |
| `GetParamAtLength(FromParam As Double, Length As Double, [out] Param As Double*)` | `void` | Returns a parameter at a given length, measured along the curve, starting from a given parameter. |
| `GetParamExtents([out] MinParam As Double*, [out] MaxParam As Double*)` | `void` | Returns the parametric extents of the curve. |
| `GetPointAtParam(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Points As SAFEARRAY(Double)*)` | `void` | Computes the corresponding model space points in the local coordinate system, given an array of parameters on the curve. |
| `GetTangent(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Tangents As SAFEARRAY(Double)*)` | `void` | Computes the unit-vector tangent at each of the points, given an array of parameter values on the curve. |
| `GetParamAtPointEx(NumPoints As Long, [in,out] Points As SAFEARRAY(Double)*, [in,out] Params As SAFEARRAY(Double)*, [GuessParams As Variant], [[in,out] MaxDeviations As Variant*], [[in,out] Flags As Variant*])` | `void` | Computes the parameter on the curve that corresponds to a given array of world space points in the coordinate system lying near the curve. |
| `GetRenderLineData(chordTol As Double, [out] pointCount As Long*, [out] Points As SAFEARRAY(Double)*, [out] lineCount As Long*, [out] pointIndices As SAFEARRAY(Long)*, [out] edgeIDs As SAFEARRAY(Long)*)` | `void` | Returns the edges and points defining them. If Tolerance <= 0, then data is returned from the geometry cache, and not from Parasolid. |
