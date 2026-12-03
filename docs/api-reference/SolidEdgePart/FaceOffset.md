<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FaceOffset

## FaceOffset

*dispinterface* · `{59F450C4-E9A3-468F-81F9-8979BA195002}`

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
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `FacesToOffset` | `Object` | read/write |  |
| `FaceOffsetBlendType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `AlongOrReverseVector` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `Distance` | `Double` | read/write |  |
| `ToReferenceEntity` | `Object` | read/write |  |
| `ToPoint` | `Object` | read/write |  |
| `DistanceFromKeyPoint` | `Double` | read/write |  |
| `AlongOrReverseDirectionToKeyPoint` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `FaceOffsetType` | [FaceOffsetConstants](enums.md#faceoffsetconstants) | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetFacesToOffset([out] FacesToOffset As SAFEARRAY(Object)*)` | `void` |  |
| `SetFacesToOffset(NumFaces As Long, FacesToOffset As SAFEARRAY(Object)*)` | `void` |  |
| `GetLiveRules([out] NumOfLiveRules As Long*, [in,out] LiveRules As SAFEARRAY(LiveRulesConstants)*, [in,out] LiveRulesOnOff As SAFEARRAY(Boolean)*)` | `void` |  |
| `SetLiveRules(NumOfLiveRules As Long, [in,out] LiveRules As SAFEARRAY(LiveRulesConstants)*, [in,out] LiveRulesOnOff As SAFEARRAY(Boolean)*)` | `void` |  |
