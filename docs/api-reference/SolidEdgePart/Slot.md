<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Slot

## Slot

*dispinterface* · `{83A71BAB-FAE5-4803-858B-CCCB5BE12C2E}`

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
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `Profile` | `Object` | read/write | Sets and returns the Profile object used to construct the referenced feature object. |
| `SlotType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `SlotEndCondition` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `SlotWidth` | `Double` | read/write |  |
| `SlotOffsetWidth` | `Double` | read/write |  |
| `SlotOffsetDepth` | `Double` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetDirection1Extent([out] ExtentType As FeaturePropertyConstants*, [out] ExtentSide As FeaturePropertyConstants*, [out] FiniteDistance As Double*)` *(hidden)* | `void` | Returns extent information for the first direction. |
| `ApplyDirection1Extent(ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object)` *(hidden)* | `void` | Applies extent information for the first direction. |
| `GetDirection2Extent([out] ExtentType As FeaturePropertyConstants*, [out] ExtentSide As FeaturePropertyConstants*, [out] FiniteDistance As Double*)` *(hidden)* | `void` | Returns extent information for the second direction. |
| `ApplyDirection2Extent(ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object)` *(hidden)* | `void` | Applies extent information for the second direction. |
| `GetFromFaceOffsetData([out] FaceOrPlane As Object*, [out] OffsetSide As OffsetSideConstants*, [out] offsetDistance As Double*)` *(hidden)* | `void` | Returns from face data. |
| `SetFromFaceOffsetData(FaceOrPlane As Object, OffsetSide As OffsetSideConstants, offsetDistance As Double)` *(hidden)* | `void` | Sets from face data. |
| `GetToFaceOffsetData([out] FaceOrPlane As Object*, [out] OffsetSide As OffsetSideConstants*, [out] offsetDistance As Double*)` *(hidden)* | `void` | Returns to face data. |
| `SetToFaceOffsetData(FaceOrPlane As Object, OffsetSide As OffsetSideConstants, offsetDistance As Double)` *(hidden)* | `void` | Sets to face data. |
| `Edit(Profile As Profile*, SlotType As FeaturePropertyConstants, SlotEndCondition As FeaturePropertyConstants, SlotWidth As Double, SlotOffsetWidth As Double, SlotOffsetDepth As Double, ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, ExtentType2 As FeaturePropertyConstants, ExtentSide2 As FeaturePropertyConstants, FiniteDistance2 As Double, KeyPointFlags2 As KeyPointExtentConstants, KeyPointOrTangentFace2 As Object, FromFaceOrPlane As Object, FromOffsetSide As OffsetSideConstants, FromOffsetDistance As Double, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double)` | `void` |  |
| `GetProfiles([out] NumProfiles As Long*, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` |  |
| `SetProfiles(NumProfiles As Long, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` |  |
| `GetBodyArray([out] MultiBodyCut As Boolean*, [out] NumberOfBodies As Long*, [out] BodyArray As SAFEARRAY(Object)*)` | `void` | Returns Body array of the referenced multi-body feature |
| `SetBodyArray(MultiBodyCut As Boolean, NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | `void` | Sets Body array of the referenced multi-body feature |
| `ResetMultiBodyCut()` | `void` |  |
