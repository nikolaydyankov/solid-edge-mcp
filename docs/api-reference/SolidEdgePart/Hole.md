<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Hole

## Hole

*dispinterface* · `{224FD15E-A413-11CE-818E-0800363A1E02}`

A type of cutout that uses a circular pattern.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `HoleData` | `Object` | read/write | Returns the HoleData object for the referenced Hole object. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `TopCap` | `Object` | read-only | Returns the top face of the referenced feature object. |
| `BottomCap` | `Object` | read-only | Returns the bottom face of a feature object. |
| `SideFaces` | `Object` | read-only | Returns a collection of all the side faces for the referenced feature object. |
| `ExtentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the extent type for the referenced object. |
| `FromPlane` | `Object` | read/write | Sets and returns the RefPlane object from which a protrusion, hole, or cutout feature begins. |
| `ToPlane` | `Object` | read/write | Sets and returns the RefPlane object from which a protrusion, hole, or cutout feature terminates. |
| `Profile` | `Object` | read/write | Sets and returns the Profile object used to construct the referenced feature object. |
| `ExtentSide` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the reference plane side for the referenced object. |
| `DraftAngle` | `Double` | read/write | Sets and returns the angle at which the hole is angled from the normal of the reference plane. |
| `Depth` | `Double` | read/write | Sets and returns the distance that the referenced object extends or removes material from a solid. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `CreatePhysicalThread` | `Boolean` | read/write | Controls the creation of Hole with Physical Thread feature in the model. |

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
| `GetBodyArray([out] MultiBodyCut As Boolean*, [out] NumberOfBodies As Long*, [out] BodyArray As SAFEARRAY(Object)*)` | `void` | Returns Body array of the referenced multi-body feature |
| `SetBodyArray(MultiBodyCut As Boolean, NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | `void` | Sets Body array of the referenced multi-body feature |
| `CreatePhysicalThreadAndReturnStatus(CreatePhysicalThread As Boolean, [out] enumPhysicalThreadErrorCode As PhysicalThreadErrorCode*)` | `void` | Controls the creation of Hole with Physical Thread feature in the model and return the status. |
| `HasExternalLink([out] HasExternalLink As Boolean*)` | `void` | Returns true if the Hole feature has external link. |
| `GetTopologyParents([out] NumTopologyParents As Long*, [in,out] TopologyParents As SAFEARRAY(Object)*)` | `void` |  |
