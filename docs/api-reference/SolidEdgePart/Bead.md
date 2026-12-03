<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Bead

## Bead

*dispinterface* · `{EA3650A0-DC36-11D2-BDA5-08003641AB02}`

Represents an occurrence of a bead feature in a Sheet Metal document.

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
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `Profile` | `Object` | read/write | Sets and returns the Profile object used to construct the referenced feature object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Side` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | The side of offset of the Bead with respect to the Plate on which it resides. |
| `CrossSectionType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | The shape of the cross section of a Bead.  Circular, U shaped, or V shaped. |
| `EndCondition` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | The end treatment applied to an open profile Bead. Formed, Lanced, or Punched |
| `RoundingOption` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Whether or not to apply rounding to the Bead feature. |
| `PunchRadius` | `Double` | read/write | The radius of the rounding applied to the punch side of the feature. |
| `DieRadius` | `Double` | read/write | The radius of the rounding applied to the die side of the feature. |
| `EndPunchWidth` | `Double` | read/write | The width of a punched end Bead. |
| `Height` | `Double` | read/write | The height of the Bead. |
| `Width` | `Double` | read/write | The width of a U shaped Bead. |
| `TaperAngle` | `Double` | read/write | The angle of the sides of a U shaped or V shaped Bead. |
| `FormRadius` | `Double` | read/write | The radius of a Circular or V shaped Bead. |
| `ProfileDefiningFace` | `Object` | read-only | Returns the profile defining face. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `GetProfiles([out] NumProfiles As Long*, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` | Returns the profiles associated with the referenced feature object. |
| `SetProfiles(NumProfiles As Long, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` | Sets the profiles associated with the referenced feature object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
