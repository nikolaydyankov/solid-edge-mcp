<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / LoftedFlange

## LoftedFlange

*dispinterface* · `{029B1231-C658-11D2-88D5-080036937503}`

An occurrence of a Lofted Flange in a Sheet Metal part.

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
| `Profile` *(hidden)* | `Object` | read/write | Sets and returns the Profile object used to construct the referenced feature object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `AutoReliefType` | [LoftedFlangeFeatureAutoReliefConstants](enums.md#loftedflangefeatureautoreliefconstants) | read/write |  |
| `AutoReliefTrimType` | [LoftedFlangeFeatureAutoReliefTrimConstants](enums.md#loftedflangefeatureautorelieftrimconstants) | read/write |  |
| `BendingMethod` | [LoftedFlangeFeatureBendingMethodConstants](enums.md#loftedflangefeaturebendingmethodconstants) | read/write |  |
| `UseGlobalBendRadius` | `Boolean` | read/write | Specifies whether or not the global bend radius is to be applied to the referenced object. |
| `BendRadius` | `Double` | read/write | Sets and returns the inside radius of the bend. |
| `BendReliefType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns a constant that specifies the Bend relief type. |
| `UseGlobalBendReliefDepth` | `Boolean` | read/write | Specifies whether or not the global bend relief depth is to be applied to the referenced object. |
| `BendReliefDepth` | `Double` | read/write | Sets and returns the depth of the bend relief for the specified object. |
| `UseGlobalBendReliefWidth` | `Boolean` | read/write | Specifies whether or not the global bend relief depth is to be applied to the referenced object. |
| `BendReliefWidth` | `Double` | read/write | Sets and returns the width of the bend relief for the specified object. |
| `UseGlobalNeutralFactor` | `Boolean` | read/write | Specifies whether or not the global neutral factor is to be applied to the referenced object. |
| `NeutralFactor` | `Double` | read/write | Sets and returns the neutral factor applied to the bend. |
| `CornerReliefType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Property That Specifies The Corner Relief Type To Be Used |
| `ExtendBendRelief` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `ConvertLegacyFeature` | `Boolean` | read/write |  |
| `UseGlobalBendCalculationMethod` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetCrossSections([out] NumCrossSections As Long*, [in,out] CrossSections As SAFEARRAY(Object)*)` | `void` | Returns the cross sections associated with the referenced feature object. |
| `SetCrossSections(NumCrossSections As Long, [in,out] CrossSections As SAFEARRAY(Object)*)` | `void` | Sets the cross sections associated with the referenced feature object. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `SetDivideBends(DivideBendCount As Long, IndexMarkLength As Double)` | `void` |  |
| `GetDivideBends([out] DivideBendCount As Long*, [out] IndexMarkLength As Double*)` | `void` |  |
| `GetVertexMapping([in,out] nNumVertexMaps As Long*, [in,out] MappedVertices1 As Variant*, [in,out] MappedVertices2 As Variant*)` | `void` |  |
| `SetVertexMapping(nNumVertexMaps As Long, MappedVertices1 As Variant, MappedVertices2 As Variant)` | `void` |  |
| `GetDivideBendsEx([out] DivideBendMethod As LoftedFlangeFeatureDivideBendConstants*, [out] DivideBendCount As Long*, [out] IndexMarkLength As Double*, [out] MaximumChordHieghtTolerance As Double*, [out] MaximumSegmentLength As Double*, [out] MaximumSegmentAngle As Double*)` | `void` |  |
| `SetDivideBendsEx(DivideBendMethod As LoftedFlangeFeatureDivideBendConstants, DivideBendCount As Long, IndexMarkLength As Double, MaximumChordHieghtTolerance As Double, MaximumSegmentLength As Double, MaximumSegmentAngle As Double)` | `void` |  |
| `GetBendCalculationMethodAndValue([out] BendCalculationMethod As BendCalculationMethodConstants*, [out] Value As Double*)` | `void` |  |
| `SetBendCalculationMethodAndValue(BendCalculationMethod As BendCalculationMethodConstants, Value As Double)` | `void` |  |
