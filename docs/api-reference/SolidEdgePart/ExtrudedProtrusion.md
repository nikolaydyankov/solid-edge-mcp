<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ExtrudedProtrusion

## ExtrudedProtrusion

*dispinterface* · `{224FD153-A413-11CE-818E-0800363A1E02}`

A protrusion with a profile that follows a linear, extruded path.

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
| `Profile` | `Object` | read/write | Sets and returns the Profile object used to construct the referenced feature object. |
| `ExtentSide` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the reference plane side for the referenced object. |
| `Depth` | `Double` | read/write | Sets and returns the distance that the referenced object extends or removes material from a solid. |
| `TopCap` | `Object` | read-only | Returns the top face of the referenced feature object. |
| `BottomCap` | `Object` | read-only | Returns the bottom face of a feature object. |
| `SideFaces` | `Object` | read-only | Returns a collection of all the side faces for the referenced feature object. |
| `ProfileSide` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the side of the profile to which material is added or removed. |
| `ExtentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the extent type for the referenced object. |
| `FromPlane` | `Object` | read/write | Sets and returns the RefPlane object from which a protrusion, hole, or cutout feature begins. |
| `ToPlane` | `Object` | read/write | Sets and returns the RefPlane object from which a protrusion, hole, or cutout feature terminates. |
| `TopCaps` | `Object` | read-only | Returns the TopCaps collection object for the reference object. |
| `BottomCaps` | `Object` | read-only | Returns the BottomCaps collection for the referenced feature object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `ConvertToCutoutAllowed` | `Boolean` | read-only | Returns True if the feature is allowed to convert to Cutout. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `GetProfiles([out] NumProfiles As Long*, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` | Returns the profiles associated with the referenced feature object. |
| `SetProfiles(NumProfiles As Long, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` | Sets the profiles associated with the referenced feature object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetFromFaceOffsetData([out] FromFaceOrPlane As Object*, [out] FromFaceOffsetSide As OffsetSideConstants*, [out] FromFaceOffsetDistance As Double*)` | `void` | Returns from face data. |
| `SetFromFaceOffsetData(FromFaceOrPlane As Object, FromFaceOffsetSide As OffsetSideConstants, FromFaceOffsetDistance As Double)` | `void` | Sets from face data. |
| `GetToFaceOffsetData([out] ToFaceOrPlane As Object*, [out] ToFaceOffsetSide As OffsetSideConstants*, [out] ToFaceOffsetDistance As Double*)` | `void` | Returns to face data. |
| `SetToFaceOffsetData(ToFaceOrPlane As Object, ToFaceOffsetSide As OffsetSideConstants, ToFaceOffsetDistance As Double)` | `void` | Sets to face data. |
| `GetDirection1Treatment([out] TreatmentType As TreatmentTypeConstants*, [out] TreatmentDraftSide As DraftSideConstants*, [out] TreatmentDraftAngle As Double*, [out] TreatmentCrownType As TreatmentCrownTypeConstants*, [out] TreatmentCrownSide As TreatmentCrownSideConstants*, [out] TreatmentCrownCurvatureSide As TreatmentCrownCurvatureSideConstants*, [out] TreatmentCrownRadiusOrOffset As Double*, [out] TreatmentCrownTakeOffAngle As Double*)` | `void` | Returns draft angle and crown information for the first direction. |
| `ApplyDirection1Treatment(TreatmentType As TreatmentTypeConstants, TreatmentDraftSide As DraftSideConstants, TreatmentDraftAngle As Double, TreatmentCrownType As TreatmentCrownTypeConstants, TreatmentCrownSide As TreatmentCrownSideConstants, TreatmentCrownCurvatureSide As TreatmentCrownCurvatureSideConstants, TreatmentCrownRadiusOrOffset As Double, TreatmentCrownTakeOffAngle As Double)` | `void` | Applies draft angle and crown information for the first direction. |
| `GetDirection2Treatment([out] TreatmentType As TreatmentTypeConstants*, [out] TreatmentDraftSide As DraftSideConstants*, [out] TreatmentDraftAngle As Double*, [out] TreatmentCrownType As TreatmentCrownTypeConstants*, [out] TreatmentCrownSide As TreatmentCrownSideConstants*, [out] TreatmentCrownCurvatureSide As TreatmentCrownCurvatureSideConstants*, [out] TreatmentCrownRadiusOrOffset As Double*, [out] TreatmentCrownTakeOffAngle As Double*)` | `void` | Returns draft angle and crown information for the second direction. |
| `ApplyDirection2Treatment(TreatmentType As TreatmentTypeConstants, TreatmentDraftSide As DraftSideConstants, TreatmentDraftAngle As Double, TreatmentCrownType As TreatmentCrownTypeConstants, TreatmentCrownSide As TreatmentCrownSideConstants, TreatmentCrownCurvatureSide As TreatmentCrownCurvatureSideConstants, TreatmentCrownRadiusOrOffset As Double, TreatmentCrownTakeOffAngle As Double)` | `void` | Applies draft angle and crown information for the second direction. |
| `GetDirection1Extent([out] ExtentType As FeaturePropertyConstants*, [out] ExtentSide As FeaturePropertyConstants*, [out] FiniteDepth As Double*)` | `void` | Returns extent information for the first direction. |
| `ApplyDirection1Extent(ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDepth As Double, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*)` | `void` | Applies extent information for the first direction. |
| `GetDirection2Extent([out] ExtentType As FeaturePropertyConstants*, [out] ExtentSide As FeaturePropertyConstants*, [out] FiniteDepth As Double*)` | `void` | Returns extent information for the second direction. |
| `ApplyDirection2Extent(ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDepth As Double, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*)` | `void` | Applies extent information for the second direction. |
| `ConvertToCutout()` | [ExtrudedCutout*](ExtrudedCutout.md) | Converts the feature to Cutout. |
| `GetThinWallOptions([out] ThinWall As Boolean*, [out] AddEndCaps As Boolean*, [out] RemoveInsideMaterial As Boolean*, [out] Thickness As Double*, [out] ThicknessSide As FeaturePropertyConstants*)` | `void` | Returns Thin Wall Options. |
| `SetThinWallOptions(ThinWall As Boolean, AddEndCaps As Boolean, RemoveInsideMaterial As Boolean, Thickness As Double, ThicknessSide As FeaturePropertyConstants)` | `void` | Sets Thin Wall Options. |
