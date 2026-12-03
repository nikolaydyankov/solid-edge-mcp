<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Hem

## Hem

*dispinterface* · `{AE63DC7F-F249-422D-94DB-F87CB8C55898}`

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
| `HemType` | [HemFeatureConstants](enums.md#hemfeatureconstants) | read/write |  |
| `BendRadius1` | `Double` | read/write | Hem Bend radius 1 |
| `FlangeLength1` | `Double` | read/write | Hem Flange Length 1 |
| `NeutralFactor` | `Double` | read/write | Hem Neutral Factor |
| `BendRadius2` | `Double` | read/write | Hem Bend radius 2 |
| `FlangeLength2` | `Double` | read/write | Hem Flange Length 2 |
| `SweepAngle` | `Double` | read/write | Hem Sweep Angle |
| `MiterType` | `Double` | read/write | Hem Miter Type |
| `MiterAngle` | `Double` | read/write | Hem Miter Angle |
| `UseGlobalBendCalculationMethod` | `Long` | read/write | Use Global Hem Bend Calculation Method |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetBendCalculationMethodAndValue([out] BendCalculationMethod As Double*, [out] Value As Double*)` | `void` | Hem Bend Calculation Method. 0-Neutral Factor, 1-BendDeduction, 2-BendAllowance |
| `SetBendCalculationMethodAndValue(BendCalculationMethod As Double, Value As Double)` | `void` | Hem Bend Calculation Method. 0-Neutral Factor, 1-BendDeduction, 2-BendAllowance |
