<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ContourFlange

## ContourFlange

*dispinterface* · `{56E0E9A0-9910-11D0-A1DE-080036EC2003}`

An occurrence of a Contour Flange feature in a Sheet Metal part.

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
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `UseGlobalBendRadius` | `Boolean` | read/write |  |
| `BendRadius` | `Double` | read/write |  |
| `UseGlobalNeutralFactor` | `Boolean` | read/write |  |
| `NeutralFactor` | `Double` | read/write |  |
| `BendReliefType` | [FlangeFeatureConstants](enums.md#flangefeatureconstants) | read/write |  |
| `UseGlobalBendReliefDepth` | `Boolean` | read/write |  |
| `BendReliefDepth` | `Double` | read/write |  |
| `UseGlobalBendReliefWidth` | `Boolean` | read/write |  |
| `BendReliefWidth` | `Double` | read/write |  |
| `CornerReliefType` | [FlangeFeatureConstants](enums.md#flangefeatureconstants) | read/write |  |
| `MitrePosition` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `MitreTypeAtStart` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `MitreTypeAtEnd` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `MitreSideAtStart` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `MitreSideAtEnd` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `MitreAngleAtStart` | `Double` | read/write |  |
| `MitreAngleAtEnd` | `Double` | read/write |  |
| `MitreCutType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `MitreBendEdgesLargerThanDefaultBendRadius` | `Boolean` | read/write |  |
| `CloseCornerType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `CloseCornerDiameter` | `Double` | read/write |  |
| `ExtendBendRelief` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `ExtentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read-only |  |
| `ExtentDistance` | `Double` | read/write |  |
| `ChainedEdges` | `Object` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `CornerGap` | `Double` | read/write | Sets or returns the face gap distance of the referenced CloseCorner object. |
| `UseGlobalBendCalculationMethod` | `Boolean` | read/write |  |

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
| `GetExtentKeyPoint([out] KeyPointOrTangentFace As Object*, [out] KeyPointFlags As KeyPointExtentConstants*)` | `void` |  |
| `SetExtentFinite(ExtentDistance As Double, ExtentSide As FeaturePropertyConstants)` | `void` |  |
| `SetExtentToKeyPoint(KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants)` | `void` |  |
| `SetExtentToEndOfEdge(ExtentSide As FeaturePropertyConstants)` | `void` |  |
| `SetExtentEdgeChain(NumEdges As Long, [in,out] Edges As SAFEARRAY(Object)*)` | `void` |  |
| `GetBendCalculationMethodAndValue([out] BendCalculationMethod As BendCalculationMethodConstants*, [out] Value As Double*)` | `void` |  |
| `SetBendCalculationMethodAndValue(BendCalculationMethod As BendCalculationMethodConstants, Value As Double)` | `void` |  |
