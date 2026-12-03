<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Dimple

## Dimple

*dispinterface* · `{5973E7A0-C723-11D2-BD97-08003641AB02}`

An occurrence of a Dimple feature in a Sheet Metal part.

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
| `Depth` | `Double` | read/write | Sets and returns the distance that the referenced object extends or removes material from a solid. |
| `DieRadius` | `Double` | read/write | Sets and returns radius value for the top of the referenced feature. |
| `DimensionType` | [DimpleFeatureConstants](enums.md#dimplefeatureconstants) | read/write | Sets and returns the type of dimension for the referenced object. |
| `RoundCorners` | [DimpleFeatureConstants](enums.md#dimplefeatureconstants) | read/write | Sets and returns a value that specifies whether or not the corners of the referenced object are to be rounded. |
| `RoundEdges` | [DimpleFeatureConstants](enums.md#dimplefeatureconstants) | read/write | Sets and returns a value that specifies whether or not the edges of the referenced object are to be rounded. |
| `DepthSide` | [DimpleFeatureConstants](enums.md#dimplefeatureconstants) | read/write | Sets and returns the material side for the referenced object. |
| `ProfileCornerRadius` | `Double` | read/write | Sets and returns the radius of the corner rounds for the referenced object. |
| `PunchRadius` | `Double` | read/write | Sets and returns the radius value at the bottom of the referenced feature. |
| `TaperAngle` | `Double` | read/write | Sets and returns the taper angle for the referenced object. |
| `Profile` | `Object` | read/write | Sets and returns the Profile object used to construct the referenced feature object. |
| `ProfileSide` | [DimpleFeatureConstants](enums.md#dimplefeatureconstants) | read/write | Sets and returns the side of the profile to which material is added or removed. |
| `MaterialSide` | [DimpleFeatureConstants](enums.md#dimplefeatureconstants) | read/write | Sets and returns the direction in which material was added to the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `ProfileDefiningFace` | `Object` | read-only | Returns the profile defining face. |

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
