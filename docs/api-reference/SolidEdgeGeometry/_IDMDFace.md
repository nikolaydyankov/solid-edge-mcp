<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDFace

## _IDMDFace

*interface* · hidden · `{09FCA062-DFBF-11D0-A275-080036C5ED02}`

Represents the elemental piece of surface data that makes up the body.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Body` | `Object` | read-only | Returns the Body object for the referenced object. |
| `Edges` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Geometry` | `Object` | read-only | Returns a 3-D geometry object whose properties and methods can extend to the topology collection. |
| `IsParamReversed` | `Boolean` | read-only | Returns a Boolean value to specify whether or not the inherent direction of the referenced object is opposed to the flow dicated by the parameterization of the underlying geometry. |
| `Loops` | `Object` | read-only | Returns the Loops object collection for the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Shell` | `Object` | read-only | Returns the Shell object for the referenced object. |
| `FacetCount(Tolerance As Double)` | `Long` | read-only | Returns the number of facets on the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `Vertices` | `Object` | read-only | Returns the Vertices object collection. |
| `Area` | `Double` | read-only | Returns the area of the referenced object. |
| `GeometryForm` | `Long` | read-only | Specifies the geometry form of the referenced object. |
| `Continuity` | `Long` | read-only | Returns the continuity of the referenced object. |
| `UpdatesCounter` | `Long` | read-only | Returns the number of times the referenced object has been modified. |
| `Style` | [FaceStyle](../SolidEdgeFramework/FaceStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `ID` | `Int` | read-only | Returns the Parasolid ID of the Face. |
| `Tag` | `Int` | read-only | Returns the Parasolid Tag of the Face. |
| `Document` | `Object` | read-only |  |
| `FeatureIDsAndNames` | `Variant` | read-only | Returns the features ID and name of the Face |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
| `GetFacetData(Tolerance As Double, [out] FacetCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [[out] Normals As Variant*], [[out] TextureCoords As Variant*])` | `void` | Returns the number of facets and the number of points on the facets for the referenced object. If Tolerance <= 0, then data is returned from the geometry cache, and not from Parasolid. |
| `GetRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `GetExactRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the exact range for the referenced object. |
| `GetDerivatives(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] UPartials As SAFEARRAY(Double)*, [in,out] VPartials As SAFEARRAY(Double)*, [in,out] UUPartials As SAFEARRAY(Double)*, [in,out] UVPartials As SAFEARRAY(Double)*, [in,out] VVPartials As SAFEARRAY(Double)*, [in,out] UUUPartials As SAFEARRAY(Double)*, [in,out] VVVPartials As SAFEARRAY(Double)*)` | `void` | Evaluates the derivatives of the referenced curve at the points given by an array of parameters on the curve. |
| `GetNormal(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Normals As SAFEARRAY(Double)*)` | `void` | Given an array of parametric points, returns normal unit vectors. |
| `GetParamAnomaly([in,out] PeriodicityU As SAFEARRAY(Double)*, [in,out] PeriodicityV As SAFEARRAY(Double)*, [out] EndSingularityU As Long*, [in,out] SingularityU As SAFEARRAY(Double)*, [out] EndSingularityV As Long*, [in,out] SingularityV As SAFEARRAY(Double)*)` | `void` | Returns information that indicates any parametric spaces with periodicity that might exist on a referenced edge. |
| `GetParamOnFace(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] OnFace As SAFEARRAY(Boolean)*)` | `void` | Determines whether specified parameter lies within the trimmed region defined by the boundaries on the surface. |
| `GetParamRange([in,out] MinParam As SAFEARRAY(Double)*, [in,out] MaxParam As SAFEARRAY(Double)*)` | `void` | Returns the parametric extents in the U, V space of the surface within which all its boundaries lie. |
| `GetPointAtParam(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] Points As SAFEARRAY(Double)*)` | `void` | Computes the corresponding model space points in the local coordinate system, given an array of parameters on the curve. |
| `GetParamAtPoint(NumPoints As Long, [in,out] Points As SAFEARRAY(Double)*, [in,out] GuessParams As SAFEARRAY(Double)*, [in,out] MaxDeviations As SAFEARRAY(Double)*, [in,out] Params As SAFEARRAY(Double)*, [in,out] Flags As SAFEARRAY(Long)*)` | `void` | Computes the parameter on the curve that corresponds to a given array of world space points in the coordinate system lying near the curve. |
| `GetTangents(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] UTangents As SAFEARRAY(Double)*, [in,out] VTangents As SAFEARRAY(Double)*)` | `void` | Computes the two unit-vector tangents, given an array of parametric points on the surface. |
| `GetCurvatures(NumParams As Long, [in,out] Params As SAFEARRAY(Double)*, [in,out] MaxTangents As SAFEARRAY(Double)*, [in,out] MaxCurvatures As SAFEARRAY(Double)*, [in,out] MinCurvatures As SAFEARRAY(Double)*)` | `void` | Computes the minimum and maximum curvatures of the surface at a given parametric point on the surface. |
| `GetBendCenterLineAttributes([out] BendAtributesExist As Boolean*, [[out] BendCenterLineEndPoints As Variant*], [[out] AttrbuteVersion As Variant*], [[out] BendRadius As Variant*], [[out] BendAngle As Variant*], [[out] BendSweepAngle As Variant*], [[out] BendOrientation As Variant*])` | `void` | Returns the bend center line attributes, if any. |
| `GetBendCenterLineAttributesEx([out] BendAtributesExist As Boolean*, [[out] BendCenterLineEndPoints As Variant*], [[out] AttrbuteVersion As Variant*], [[out] BendRadius As Variant*], [[out] BendAngle As Variant*], [[out] BendSweepAngle As Variant*], [[out] BendOrientation As Variant*])` | `void` | Returns the bend center line attributes, if any. |
| `GetParamAtPointEx(NumPoints As Long, [in,out] Points As SAFEARRAY(Double)*, [in,out] Params As SAFEARRAY(Double)*, [GuessParams As Variant], [[in,out] MaxDeviations As Variant*], [[in,out] Flags As Variant*])` | `void` | Computes the parameter on the curve that corresponds to a given array of world space points in the coordinate system lying near the curve. |
| `GetRGBAVals([out] RVal As Double*, [out] GVal As Double*, [out] BVal As Double*, [out] AVal As Double*)` | `void` | Returns the RGB color values of the Face. |
| `GetRenderLineData(chordTol As Double, [out] pointCount As Long*, [out] Points As SAFEARRAY(Double)*, [out] lineCount As Long*, [out] pointIndices As SAFEARRAY(Long)*, [out] edgeIDs As SAFEARRAY(Long)*)` | `void` | Returns the edges and points defining them. If Tolerance <= 0, then data is returned from the geometry cache, and not from Parasolid. |
| `GetFacetDataEx(Tolerance As Double, [out] pointCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [out] FacetCount As Long*, [in,out] FacetPointIndices As SAFEARRAY(Long)*, [[out] NormalCount As Variant*], [[out] Normals As Variant*], [[out] FacetNormalIndices As Variant*], [[out] TextureCoordsCount As Variant*], [[out] TextureCoords As Variant*], [[out] FacetTextureCoordsIndices As Variant*])` | `void` | Returns the number of facets and the number of points on the facets for the referenced object. If Tolerance <= 0, then data is returned from the geometry cache, and not from Parasolid. |
