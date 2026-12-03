<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FaceMove

## FaceMove

*dispinterface* · `{AEBD17DC-6E59-4F56-AD94-51B5439BA150}`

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
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Distance` | `Double` | read/write |  |
| `FaceMoveType` | [FaceMoveConstants](enums.md#facemoveconstants) | read/write |  |
| `FaceMoveBlendType` | [FaceMoveConstants](enums.md#facemoveconstants) | read/write |  |
| `offsetDistance` | `Double` | read/write |  |
| `FacesToMove` | `Object` | read/write |  |
| `Point1Of2PointVector` | `Object` | read/write |  |
| `Point2Of2PointVector` | `Object` | read/write |  |
| `FaceAlongNormalToMove` | `Object` | read/write |  |
| `EdgeAlongDirectionToMove` | `Object` | read/write |  |
| `InPlane` | `Object` | read/write |  |
| `FromPoint` | `Object` | read/write |  |
| `ToPoint` | `Object` | read/write |  |
| `AlongOrReverseVector` | [FaceMoveConstants](enums.md#facemoveconstants) | read/write |  |
| `OffsetAlongOrReverseVector` | [FaceMoveConstants](enums.md#facemoveconstants) | read/write |  |
| `ConnectedFaceType` | [MoveConnectedFaceTypes](enums.md#moveconnectedfacetypes) | read/write |  |
| `PrecedenceConstant` | [MovePrecedenceConstants](enums.md#moveprecedenceconstants) | read/write |  |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` |  |
| `GetFacesToMove([out] FacesToMove As SAFEARRAY(Object)*)` | `void` |  |
| `SetFacesToMove(NumFaces As Long, FacesToMove As SAFEARRAY(Object)*)` | `void` |  |
| `GetLiveRules([out] NumOfLiveRules As Long*, [in,out] LiveRules As SAFEARRAY(LiveRulesConstants)*, [in,out] LiveRulesOnOff As SAFEARRAY(Boolean)*)` | `void` |  |
| `SetLiveRules(NumOfLiveRules As Long, [in,out] LiveRules As SAFEARRAY(LiveRulesConstants)*, [in,out] LiveRulesOnOff As SAFEARRAY(Boolean)*)` | `void` |  |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
