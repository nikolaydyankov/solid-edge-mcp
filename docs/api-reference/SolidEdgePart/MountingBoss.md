<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MountingBoss

## MountingBoss

*dispinterface* · `{0DC77F17-9BD1-4B1A-869F-BD152ADCFA5B}`

An occurrence of a mounting boss feature.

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
| `PatternPlane` | `Object` | read-only | Returns the PatternPlane for the referenced object. |
| `NumberInputFeatures` | `Long` | read-only | Returns the number of input features for the referenced feature. |
| `Transforms` | `Variant` | read-only | Returns a read-only variant. |
| `OccurrenceIndex(pFeature As Object)` | `Long` | read-only | Returns the index for the feature occurrence for the referenced object. |
| `BossDiameter` | `Double` | read/write | Specifies the diameter of the referenced MountingBoss object. |
| `MountingHoleEnabled` | `Boolean` | read/write | Specifies whether mounting hole is enabled for the referenced object. |
| `MountingHoleDiameter` | `Double` | read/write | Specifies the diameter of the mounting hole. |
| `MountingHoleDepth` | `Double` | read/write | Specifies the depth of the mounting hole. |
| `RibsEnabled` | `Boolean` | read/write | Specifies whether ribs are enabled. |
| `NumberOfRibs` | `Long` | read/write | Specifies the number of ribs. |
| `RibThickness` | `Double` | read/write | Specifies the thickness of the ribs. |
| `RibOffset` | `Double` | read/write | Specifies the distance the ribs are offset from the top surface. |
| `RibExtent` | `Double` | read/write | Specifies the distance the ribs protrude from the side of the referenced object. |
| `RibGrade` | `Double` | read/write | Specifies the angle of the ribs relative to the top face of the referenced MountingBoss object. |
| `RibTaper` | `Double` | read/write | Specifies the angle of the ribs relative to the cylindrical body. |
| `DraftEnabled` | `Boolean` | read/write | Specifies whether draft is enabled. |
| `DraftAngle` | `Double` | read/write | Specifies the draft angle. |
| `RoundEnabled` | `Boolean` | read/write | Specifies whether rounding is enabled. |
| `RoundRadius` | `Double` | read/write | Specifies the radius of the round. |
| `ProfilePlaneSide` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Specifies the profile plane side for the referenced object. |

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
| `GetInputFeatures([in,out] InputFeatures As SAFEARRAY(Object)*)` | `void` | Returns the input feature for the referenced feature. |
| `GetNumberOfOccurrences([out] numOccurrences As Long*, [out] numFeaturesPerOccurrence As Long*)` | `void` | Returns the number of occurrences for the referenced pattern object. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetProfilesOfInputFeatures([out] NumProfiles As Long*, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` |  |
