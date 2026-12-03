<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Flange

## Flange

*dispinterface* · `{97927070-6E48-11D0-B8C7-0800366A5402}`

An occurrence of a Flange feature on a Sheet Metal part.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `HotEdge` | `Object` | read-only | Returns the HotEdge object for the referenced Flange object. |
| `ConstructionEdge` | `Object` | read-only | Returns the ConstructionEdge object for the referenced Flange object. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Profile` | `Object` | read/write | Sets and returns the Profile object used to construct the referenced feature object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `UseGlobalBendRadius` | `Boolean` | read/write | Specifies whether or not the global bend radius is to be applied to the referenced object. |
| `BendRadius` | `Double` | read/write | Sets and returns the inside radius of the bend. |
| `BendReliefType` | [FlangeFeatureConstants](enums.md#flangefeatureconstants) | read/write | Sets and returns a constant that specifies the Bend relief type. |
| `UseGlobalBendReliefDepth` | `Boolean` | read/write | Specifies whether or not the global bend relief depth is to be applied to the referenced object. |
| `BendReliefDepth` | `Double` | read/write | Sets and returns the depth of the bend relief for the specified object. |
| `UseGlobalBendReliefWidth` | `Boolean` | read/write | Specifies whether or not the global bend relief depth is to be applied to the referenced object. |
| `BendReliefWidth` | `Double` | read/write | Sets and returns the width of the bend relief for the specified object. |
| `UseGlobalNeutralFactor` | `Boolean` | read/write | Specifies whether or not the global neutral factor is to be applied to the referenced object. |
| `NeutralFactor` | `Double` | read/write | Sets and returns the neutral factor applied to the bend. |
| `FlangeMaterialSide` | [FlangeFeatureConstants](enums.md#flangefeatureconstants) | read/write | Specifies the flange location. |
| `CornerReliefType` | [FlangeFeatureConstants](enums.md#flangefeatureconstants) | read/write | Property That Specifies The Corner Relief Type To Be Used |
| `OffsetType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `OffsetValue` | `Double` | read/write |  |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `BendAngle` | `Double` | read/write |  |
| `UseGlobalBendCalculationMethod` | `Boolean` | read/write | Specifies whether or not the global bend calculation method is to be applied to the referenced feature object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetProfiles([out] NumProfiles As Long*, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` | Returns the profiles associated with the referenced feature object. |
| `SetProfiles(NumProfiles As Long, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` | Sets the profiles associated with the referenced feature object. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `SetMatchFace(MatchFace As Object, MatchFaceOffsetType As FeaturePropertyConstants, MatchFaceOffsetValue As Double)` | `void` |  |
| `GetMatchFace([out] MatchFace As Object*, [out] MatchFaceOffsetType As FeaturePropertyConstants*, [out] MatchFaceOffsetValue As Double*)` | `void` |  |
| `GetBendCalculationMethodAndValue([out] BendCalculationMethod As BendCalculationMethodConstants*, [out] Value As Double*)` | `void` | Gets the bend calculation method and value for the referenced feature object. |
| `SetBendCalculationMethodAndValue(BendCalculationMethod As BendCalculationMethodConstants, Value As Double)` | `void` | Sets the bend calculation method and value for the referenced feature object. |
