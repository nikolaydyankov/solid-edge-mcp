<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SurfaceByBoundary

## SurfaceByBoundary

*dispinterface* · `{681F5902-8DF1-45A8-83E6-13F42DE88E73}`

Represents an occurrence of a surface defined by input edges.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `DropParents()` | `void` | Removes associative connection with parents, so that it can not edited or recomputed. |
| `get_Tangent()` | [SurfaceByBoundaryConstants](enums.md#surfacebyboundaryconstants) | Returns tangent option for a surface by boundary object. |
| `put_Tangent(TangentOption As SurfaceByBoundaryConstants)` | `void` | Sets tangent option for a surface by boundary object. |
| `get_SBBOptions([in,out] npFillPreference As SurfaceByBoundaryFillPreference*, [in,out] npInternalSmoothness As SurfaceByBoundaryInternalSmoothness*, [in,out] npPatchTopology As SurfaceByBoundaryPatchTopology*, [in,out] NumGuideCurves As Long*, [in,out] paGuideCurves As SAFEARRAY(Object)*)` | `void` |  |
| `put_SBBOptions(npFillPreference As SurfaceByBoundaryFillPreference, npInternalSmoothness As SurfaceByBoundaryInternalSmoothness, npPatchTopology As SurfaceByBoundaryPatchTopology, NumGuideCurves As Long, [in,out] paGuideCurves As SAFEARRAY(Object)*)` | `void` |  |
| `get_BoundaryEdgesAndItsTangentTypes([out] NumberOfEdgesForTangentTypes As Long*, [in,out] paEdgesForTangentTypes As SAFEARRAY(Object)*, [in,out] paTangentTypes As SAFEARRAY(SurfaceByBoundaryTangencyType)*)` | `void` |  |
| `put_BoundaryEdgesAndItsTangentTypes(NumberOfEdgesForTangentTypes As Long, [in,out] paEdgesForTangentTypes As SAFEARRAY(Object)*, [in,out] paTangentTypes As SAFEARRAY(SurfaceByBoundaryTangencyType)*)` | `void` |  |
| `get_TangetFaces([out] NumTangentFaces As Long*, [in,out] paTangentFaces As SAFEARRAY(Object)*)` | `void` |  |
| `put_TangetFaces(NumTangentFaces As Long, [in,out] paTangentFaces As SAFEARRAY(Object)*)` | `void` |  |
| `get_GuideCurves([out] NumGuideCurves As Long*, [in,out] paGuideCurves As SAFEARRAY(Object)*)` | `void` |  |
| `put_GuideCurves(NumGuideCurves As Long, [in,out] paGuideCurves As SAFEARRAY(Object)*)` | `void` |  |
| `get_CloseBoundaryOption([out] CloseBoundaryOption As Long*)` | `void` |  |
| `put_CloseBoundaryOption(CloseBoundaryOption As Long)` | `void` |  |
| `get_PatchToplogyOption([out] npPatchTopology As SurfaceByBoundaryPatchTopology*)` | `void` |  |
| `put_PatchToplogyOption(npPatchTopology As SurfaceByBoundaryPatchTopology)` | `void` |  |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
