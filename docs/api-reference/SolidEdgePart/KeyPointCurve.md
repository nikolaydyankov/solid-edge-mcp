<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / KeyPointCurve

## KeyPointCurve

*dispinterface* · `{D05CD4B3-A3D6-11D3-AF0F-00500471C49E}`

Represents an occurrence of a KeyPointCurve construction element.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `EndParentEdge` | `Object` | read/write | Sets and returns the Edge object from which the last keypoint in the curve was derived for the referenced KeypointCurve object. |
| `EndpointEndCondition` | [KeypointEndConditionConstants](enums.md#keypointendconditionconstants) | read/write | Sets and returns the end condition of the last keypoint in the curve for the referenced KeypointCurve object. |
| `EndpointMagnitude` | `Double` | read/write | Sets and returns the direction and degree of influence of the EndpointEdge on the curvature of the curve at the endpoint. |
| `StartParentEdge` | `Object` | read/write | Sets and returns the Edge object from which the first keypoint in the curve was derived for the referenced KeypointCurve object. |
| `StartpointEndCondition` | [KeypointEndConditionConstants](enums.md#keypointendconditionconstants) | read/write | Sets and returns the end condition of the first keypoint in the curve for the referenced KeypointCurve object. |
| `StartpointMagnitude` | `Double` | read/write | Sets and returns the direction and degree of influence of the StartpointEdge on the curvature of the curve at the startpoint. |
| `ShowCurvatureComb` | `Boolean` | read/write | Toggles the display of curvature combs for the referenced object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `InsertPoint(EdgeToInsert As Object, KeypointConstant As KeyPointType, KeypointIndexToInsertBefore As Long)` | `void` | Inserts a keypoint in the referenced curve before a specified point. |
| `InsertPointEx(XPos As Double, YPos As Double, ZPos As Double, KeypointIndexToInsertBefore As Long)` | `void` | Inserts a space point in the referenced curve before a specified point. |
| `RemovePoint(KeypointIndex As Long)` | `void` | Removes a keypoint from the curve for the referenced KeyPointCurve object. |
| `GetAllPoints([out] NumPoints As Long*, [in,out] PointIndices As SAFEARRAY(Long)*, [in,out] PointTypeConsts As SAFEARRAY(PointTypeConstants)*, [in,out] KeyPointObjs As SAFEARRAY(Object)*, [in,out] KeyPointTypeConsts As SAFEARRAY(KeyPointType)*, [in,out] PointPositions As SAFEARRAY(Double)*)` | `void` |  |
| `SetFixedLength(dCurveLength As Double, FixedLengthConstraintDirection As SEFixedLengthConstraintDirection, ConstraintGeometry As Object)` | `void` |  |
| `GetFixedLength([out] pdCurveLength As Double*, [out] pFixedLengthConstraintDirection As SEFixedLengthConstraintDirection*, [out] pConstraintGeometry As Object*)` | `void` |  |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `DropParents()` | `void` | Removes associative connection with parents, so that it can not edited or recomputed. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
