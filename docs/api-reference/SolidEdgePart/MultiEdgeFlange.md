<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MultiEdgeFlange

## MultiEdgeFlange

*dispinterface* · `{3830B66C-37BD-4AEA-B0AA-FE051CA64E22}`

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
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Miter` | `Boolean` | read/write | Property that specifies Miter condition for Multi Edge Flange |
| `UseGlobalBendRadius` | `Boolean` | read/write | Specifies whether or not the global bend radius is to be applied to the referenced object. |
| `BendAngle` | `Double` | read/write | Property that specifies bend angle for Multi Edge Flange |
| `BendRadius` | `Double` | read/write | Sets and returns the inside radius of the bend. |
| `CornerReliefType` | [FlangeFeatureConstants](enums.md#flangefeatureconstants) | read/write | Property That Specifies The Corner Relief Type To Be Used |
| `BendReliefType` | [FlangeFeatureConstants](enums.md#flangefeatureconstants) | read/write | Sets and returns a constant that specifies the Bend relief type. |
| `UseGlobalBendReliefWidth` | `Boolean` | read/write | Specifies whether or not the global bend relief depth is to be applied to the referenced object. |
| `BendReliefWidth` | `Double` | read/write | Sets and returns the width of the bend relief for the specified object. |
| `UseGlobalBendReliefDepth` | `Boolean` | read/write | Specifies whether or not the global bend relief depth is to be applied to the referenced object. |
| `BendReliefDepth` | `Double` | read/write | Sets and returns the depth of the bend relief for the specified object. |
| `UseGlobalNeutralFactor` | `Boolean` | read/write | Specifies whether or not the global neutral factor is to be applied to the referenced object. |
| `NeutralFactor` | `Double` | read/write | Sets and returns the neutral factor applied to the bend. |
| `FlangeMaterialSide` | [FlangeFeatureConstants](enums.md#flangefeatureconstants) | read/write | Specifies the Multi Edge Flange location. |
| `OffsetType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Property that specifies offset type for Multi Edge Flange |
| `OffsetValue` | `Double` | read/write | Property that specifies offset value for Multi Edge Flange |
| `UseGlobalBendCalculationMethod` | `Boolean` | read/write | Specifies whether or not the global bend calculation method is to be applied to the referenced feature object. |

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
| `GetMultiEdgeFlangeFeatureData([[out] Edges As Variant*], [[out] FlangeSide As Variant*], [[out] dFlangeLength As Variant*], [[out] ThicknessSide As Variant*], [[out] InsideRadius As Variant*], [[out] DimSide As Variant*], [[out] BRType As Variant*], [[out] BRWidth As Variant*], [[out] BRDepth As Variant*], [[out] ExtendeliefType As Variant*], [[out] bIncludeReliefInWidth As Variant*], [[out] CRType As Variant*], [[out] NeutralFactor As Variant*], [[out] BnParamType As Variant*], [[out] BendAngle As Variant*], [[out] FlangeType As Variant*], [[out] dWidthOrOffset1 As Variant*], [[out] dWidthOrOffset2 As Variant*], [[out] bApplyMiter As Variant*], [[out] OffsetType As Variant*], [[out] OffsetValue As Variant*], [[out] bApplyAutoTrim As Variant*], [[out] TrimGapValue As Variant*], [[out] pKeyPointObj As Variant*], [[out] pKeyPointFlags As Variant*])` | `void` | Get all parameters for Multi Flange |
| `SetMultiEdgeFlangeFeatureData(Edges As Variant, FlangeSide As FeaturePropertyConstants, dFlangeLength As Double, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRDepth As Variant], [ExtendeliefType As Variant], [bIncludeReliefInWidth As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [dWidthOrOffset1 As Variant], [dWidthOrOffset2 As Variant], [bApplyMiter As Variant], [OffsetType As Variant], [OffsetValue As Variant], [bApplyAutoTrim As Variant], [TrimGapValue As Variant], [pKeyPointObj As Variant], [KeyPointFlags As Variant])` | `void` | Set all parameters for Multi Flange |
| `GetMultiEdgeFlangeBendReliefData([out] BRType As FlangeFeatureConstants*, [out] BRWidth As Double*, [out] BRDepth As Double*, [out] ExtendeliefType As FeaturePropertyConstants*, [out] bIncludeReliefInWidth As Boolean*)` | `void` | Get bend relief parameters |
| `SetMultiEdgeFlangeBendReliefData(BRType As FlangeFeatureConstants, BRWidth As Double, BRDepth As Double, ExtendeliefType As FeaturePropertyConstants, bIncludeReliefInWidth As Boolean)` | `void` | Set bend relief parameters |
| `GetMultiEdgeFlangeOffsetData([out] OffsetType As FeaturePropertyConstants*, [out] OffsetValue As Double*)` | `void` | Get offset data |
| `SetMultiEdgeFlangeOffsetData(OffsetType As FeaturePropertyConstants, OffsetValue As Double)` | `void` | Set offset data |
| `GetMultiEdgeFlangeTrimData([[out] bApplyAutoTrim As Boolean*], [[out] TrimGapValue As Double*])` | `void` | Get trim data |
| `SetMultiEdgeFlangeTrimData(bApplyAutoTrim As Boolean, TrimGapValue As Double)` | `void` | Set trim data |
| `GetInputEdges([out] Edges As Variant*)` | `void` | Get Edges for Multi Edge Flange creation |
| `SetInputEdges(Edges As Variant)` | `void` | Set Edges for Multi Edge Flange creation |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetMultiEdgeFlangeKeyPoint(pKeyPointObj As Object*, pKeyPointFlags As KeyPointExtentConstants*)` | `void` | Get keypoint that defines Multi Edge Flange hieght |
| `SetMultiEdgeFlangeKeyPoint(pKeyPointObj As Object, KeyPointFlags As KeyPointExtentConstants)` | `void` | Set keypoint that defines Multi Edge Flange hieght |
| `GetMultiEdgeFlangeTypeData([out] FlangeType As FeaturePropertyConstants*, [[out] dWidthOrOffset1 As Variant*], [[out] dWidthOrOffset2 As Variant*])` | `void` | Get type of Multi Edge Flange |
| `SetMultiEdgeFlangeTypeData(FlangeType As FeaturePropertyConstants, [dWidthOrOffset1 As Variant], [dWidthOrOffset2 As Variant])` | `void` | Set type of Multi Edge Flange |
| `GetBendCalculationMethodAndValue([out] BendCalculationMethod As BendCalculationMethodConstants*, [out] Value As Double*)` | `void` | Gets the bend calculation method and value for the referenced feature object. |
| `SetBendCalculationMethodAndValue(BendCalculationMethod As BendCalculationMethodConstants, Value As Double)` | `void` | Sets the bend calculation method and value for the referenced feature object. |
