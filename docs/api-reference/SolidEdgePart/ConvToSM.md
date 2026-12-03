<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ConvToSM

## ConvToSM

*dispinterface* · `{C0AE75C6-7B06-4D47-95FF-4E5B13EF1489}`

An occurrence of Convert to Sheet Metal feature.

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
| `Reference` | `Object` | read/write | Reference face |
| `UseGlobalBendReliefWidth` | `Boolean` | read/write | Specifies whether or not the global bend relief width is to be applied to the referenced object. |
| `BendReliefWidth` | `Double` | read/write | Sets and returns the width of the bend relief for the specified object. |
| `UseGlobalBendReliefDepth` | `Boolean` | read/write | Specifies whether or not the global bend relief depth is to be applied to the referenced object. |
| `BendReliefDepth` | `Double` | read/write | Sets and returns the depth of the bend relief for the specified object. |
| `UseGlobalBendRadius` | `Boolean` | read/write | Specifies whether or not the global bend radius is to be applied to the referenced object. |
| `BendRadius` | `Double` | read/write | Sets and returns the inside radius of the bend. |
| `UseGlobalNeutralFactor` | `Boolean` | read/write | Specifies whether or not the global neutral factor is to be applied to the referenced object. |
| `NeutralFactor` | `Double` | read/write | Sets and returns the neutral factor applied to the bend. |
| `UseGlobalBendCalculationMethod` | `Boolean` | read/write | Specifies whether or not the global bend calculation method is to be applied to the referenced feature object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `GetEdgeArray([out] nEdgeNum As Long*, [in,out] EdgesArray As SAFEARRAY(Object)*)` | `void` | Array of edges/curves. |
| `GetBendCalculationMethodAndValue([out] BendCalculationMethod As BendCalculationMethodConstants*, [out] Value As Double*)` | `void` | Gets the bend calculation method and value for the referenced feature object. |
| `SetBendCalculationMethodAndValue(BendCalculationMethod As BendCalculationMethodConstants, Value As Double)` | `void` | Sets the bend calculation method and value for the referenced feature object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
