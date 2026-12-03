<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Bend

## Bend

*dispinterface* · `{F56260F6-A46C-11D2-99C1-080036947803}`

An occurrence of a Bend feature in a Part document.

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
| `Profile` | `Object` | read/write | Sets and returns the Profile object used to construct the referenced feature object. |
| `ExtentSide` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the reference plane side for the referenced object. |
| `BendReliefDepth` | `Double` | read/write | Sets and returns the depth of the bend relief for the specified object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `BendAngle` | `Double` | read/write | Sets and returns the angle of the bend with respect to the stationary portion of the face to which the bend is added. |
| `BendDirection` | [BendFeatureConstants](enums.md#bendfeatureconstants) | read/write | Sets and returns a constant that specifies the direction in which the MovingSide will move to create the new face. |
| `BendParamType` | [BendFeatureConstants](enums.md#bendfeatureconstants) | read-only | Sets and returns the method to be used when specifying the bend neutral factor. |
| `BendPZLSide` | [BendFeatureConstants](enums.md#bendfeatureconstants) | read/write | Sets and returns a constant value that specifies the location of the created bend and face with respect to the profile. |
| `BendRadius` | `Double` | read/write | Sets and returns the inside radius of the bend. |
| `BendReliefType` | [BendFeatureConstants](enums.md#bendfeatureconstants) | read/write | Sets and returns a constant that specifies the Bend relief type. |
| `BendState` | [BendFeatureConstants](enums.md#bendfeatureconstants) | read/write | Sets and returns a constant that specifies whether the feature is created in the bent state or the flattened state. |
| `ExtendMoldLines` | [BendFeatureConstants](enums.md#bendfeatureconstants) | read/write | Sets and returns a constant that specifies whether or not to extend mold lines. |
| `MovingSide` | [BendFeatureConstants](enums.md#bendfeatureconstants) | read/write | Sets and returns a constant that specifies the side of the base part, with respect to the profile, that will move to become the created face. |
| `NeutralFactor` | `Double` | read/write | Sets and returns the neutral factor applied to the bend. |
| `UseGlobalBendRadius` | `Boolean` | read/write | Specifies whether or not the global bend radius is to be applied to the referenced object. |
| `UseGlobalBendReliefDepth` | `Boolean` | read/write | Specifies whether or not the global bend relief depth is to be applied to the referenced object. |
| `UseGlobalBendReliefWidth` | `Boolean` | read/write | Specifies whether or not the global bend relief width is to be applied to the referenced object. |
| `UseGlobalNeutralFactor` | `Boolean` | read/write | Specifies whether or not the global neutral factor is to be applied to the referenced object. |
| `CornerReliefType` | [BendFeatureConstants](enums.md#bendfeatureconstants) | read/write | Sets and returns the corner relief type. |
| `BendReliefWidth` | `Double` | read/write | Sets and returns the width of the bend relief. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `ExtendBendRelief` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `UseGlobalBendCalculationMethod` | `Boolean` | read/write | Specifies whether or not the global bend calculation method is to be applied to the referenced feature object. |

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
| `GetBendCalculationMethodAndValue([out] BendCalculationMethod As BendCalculationMethodConstants*, [out] Value As Double*)` | `void` | Gets the bend calculation method and value for the referenced feature object. |
| `SetBendCalculationMethodAndValue(BendCalculationMethod As BendCalculationMethodConstants, Value As Double)` | `void` | Sets the bend calculation method and value for the referenced feature object. |
