<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Blank

## Blank

*dispinterface* · `{2C6F6C08-D09A-4C3E-8F80-3ECF9E6C9DA5}`

Blank Feature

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
| `Thickness` | `Double` | read/write | Blank Thickness setting |
| `AccuracyFactor` | `Int` | read/write | Blank Accuracy Factor setting |
| `offsetDistance` | `Double` | read/write | Blank Offset setting |
| `RemoveLoopsOption` | `Boolean` | read/write | Blank Remove Loops setting |
| `HardeningCoefficient` | `Double` | read/write | Blank Hardening Coefficient value |
| `StrengthCoefficient` | `Double` | read/write | Blank Strength Coefficient value |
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
| `GetDrawDirection([out] DrawDirectionX As Double*, [out] DrawDirectionY As Double*, [out] DrawDirectionZ As Double*)` | `void` | Blank Draw Direction setting |
| `SetDrawDirection(DrawDirectionX As Double, DrawDirectionY As Double, DrawDirectionZ As Double)` | `void` | Blank Draw Direction setting |
| `GetInputFaces([in,out] FaceArray As SAFEARRAY(Object)*)` | `void` | Collection of Blank Input Faces |
| `SetInputFaces(nNumFaces As Int, FaceArray As SAFEARRAY(Object)*)` | `void` | Collection of Blank Input Faces |
| `SetCutSizeValues(MaxCutSizeX As Double, MaxCutSizeY As Double, ShowRangeBox As Boolean, AlarmOnX As Boolean, AlarmOnY As Boolean, UseDefaultValues As Boolean)` | `void` | Blank Cut Size value settings |
| `GetCutSizeValues([out] MaxCutSizeX As Double*, [out] MaxCutSizeY As Double*, [out] ShowRangeBox As Boolean*, [out] AlarmOnX As Boolean*, [out] AlarmOnY As Boolean*, [out] UseDefaultValues As Boolean*)` | `void` | Blank Cut Size value settings |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
