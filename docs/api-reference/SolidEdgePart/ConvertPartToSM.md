<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ConvertPartToSM

## ConvertPartToSM

*dispinterface* · `{0C48416C-5ACA-49FD-8DAA-C876BFAF7A95}`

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
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `RipGap` | `Double` | read/write |  |
| `UseGlobalBendRadius` | `Boolean` | read/write |  |
| `InnerBendRadius` | `Double` | read/write |  |
| `BendReliefType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `UseGlobalBendReliefDepth` | `Boolean` | read/write |  |
| `BendReliefDepth` | `Double` | read/write |  |
| `UseGlobalBendReliefWidth` | `Boolean` | read/write |  |
| `BendReliefWidth` | `Double` | read/write |  |
| `UseGlobalNeutralFactor` | `Boolean` | read/write |  |
| `NeutralFactor` | `Double` | read/write |  |
| `CornerTreatmentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `CornerClosureType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `FlipClosureOrder` | `Boolean` | read/write |  |
| `OverlapRatio` | `Double` | read/write |  |
| `CornerTreatmentDiameter` | `Double` | read/write |  |
| `OffsetValue` | `Double` | read/write |  |
| `KeepParentBody` | `Boolean` | read/write |  |
| `RemoveInternalLoops` | `Boolean` | read/write |  |
| `Thickness` | `Double` | read/write |  |
| `ThickenDirection` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `Angle` | `Double` | read/write |  |
| `Width` | `Double` | read/write |  |
| `UseGlobalBendCalculationMethod` | `Boolean` | read/write | Bend Calculation Method Property on the Feature |
| `BendDeduction` | `Double` | read/write | Bend Deduction Method Property on the Feature |
| `BendAllowance` | `Double` | read/write | Bend Allowance Method Property on the Feature |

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
| `GetEdgesAndFaces([in,out] NumEdgesAndFaces As Long*, [in,out] EdgesAndFaces As SAFEARRAY(Object)*)` | `void` |  |
| `SetEdgesAndFaces(NumEdgesAndFaces As Long, [in,out] EdgesAndFaces As SAFEARRAY(Object)*)` | `void` |  |
| `GetRipEdges([in,out] NumRipEdges As Long*, [in,out] RipEdges As SAFEARRAY(Object)*)` | `void` |  |
| `SetRipEdges(NumRipEdges As Long, [in,out] RipEdges As SAFEARRAY(Object)*)` | `void` |  |
| `GetRipVertices([in,out] NumRipVertices As Long*, [in,out] RipVertices As SAFEARRAY(Object)*)` | `void` |  |
| `SetRipVertices(NumRipVertices As Long, [in,out] RipVertices As SAFEARRAY(Object)*)` | `void` |  |
| `OverrideBendParameters(InputBendEdge As Object, InnerBendRadius As Double, BendReliefType As FeaturePropertyConstants, BendReliefDepth As Double, BendReliefWidth As Double, NeutralFactor As Double)` | `void` |  |
| `OverrideCloseCornerParameters(InputCloseCornerVertex As Object, CornerClosureType As FeaturePropertyConstants, OverlapRatio As Double, FlipClosureOrder As Boolean, CornerTreatmentType As FeaturePropertyConstants, CornerTreatmentDiameter As Double, Offset As Double, Angle As Double, Width As Double)` | `void` |  |
| `GetOverriddenBendParameters(InputBendEdge As Object, [[out] InnerBendRadius As Variant*], [[out] BendReliefType As Variant*], [[out] BendReliefDepth As Variant*], [[out] BendReliefWidth As Variant*], [[out] NeutralFactor As Variant*])` | `void` |  |
| `GetOverriddenCloseCornerParameters(InputCloseCornerVertex As Object, [[out] CornerClosureType As Variant*], [[out] OverlapRatio As Variant*], [[out] FlipClosureOrder As Boolean*], [[out] CornerTreatmentType As Variant*], [[out] CornerTreatmentDiameter As Variant*], [[out] Offset As Variant*], [[out] Angle As Variant*], [[out] Width As Variant*])` | `void` |  |
| `GetOverriddenBendCalculationParameters(InputBendEdge As Object, [out] BendCalculationMethod As BendCalculationMethodConstants*, [out] BendalculationMethodValue As Double*)` | `void` | Get Overridden Bend Calculation Parameters: Bend Deduction/Allowance Method/Value |
| `OverrideBendCalculationParameters(InputBendEdge As Object, BendCalculationMethod As BendCalculationMethodConstants, BendalculationMethodValue As Double)` | `void` | Set Overridden Bend Calculation Parameters: Bend Deduction/Allowance Method/Value |
