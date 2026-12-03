<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / _IWeldExtrudedCutoutFeatureAuto

## _IWeldExtrudedCutoutFeatureAuto

*interface* · hidden · `{578D3070-4D20-11D4-A42B-0004AC96A939}`

Represents an instance of a WeldExtrudedCutout feature in a Weldment model.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `GetEdgesByModel(WeldPartOrBeadModel As Object, EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns the edges of a part occurrence specified by the input model. |
| `GetFacesByModel(WeldPartOrBeadModel As Object, FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns the faces of a part occurrence specified by the input model. |
| `GetFacesByModelAndRay(WeldPartOrBeadModel As Object, xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns the faces of a part occurrence specified by the input model and a ray. |
| `GetTopCapsByModel(WeldPartOrBeadModel As Object)` | `Object` | read-only | Returns a collection of top cap faces of the weldment feature for the specified model. |
| `GetBottomCapsByModel(WeldPartOrBeadModel As Object)` | `Object` | read-only | Returns a collection of bottom cap faces for the specified model. |
| `GetSideFacesByModel(WeldPartOrBeadModel As Object)` | `Object` | read-only | Returns a collection of side faces of the weldment feature from the specified model. |
| `ExtentSide` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the reference plane side for the referenced object. |
| `Depth` | `Double` | read/write | Sets and returns the distance that the referenced object extends or removes material from a solid. |
| `ProfileSide` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the side of the profile to which material is added or removed. |
| `ExtentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the extent type for the referenced object. |
| `FromPlane` | `Object` | read/write | Sets and returns the RefPlane object from which a protrusion, hole, or cutout feature begins. |
| `ToPlane` | `Object` | read/write | Sets and returns the RefPlane object from which a protrusion, hole, or cutout feature terminates. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `GetRangeByModel(WeldPartOrBeadModel As Object, [out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the range of a part occurrence specified by an input model. |
| `GetInputModels([in,out] InputModels As SAFEARRAY(Object)*)` | `void` | Returns the objects that are input to the weldment feature. |
| `GetProfiles([out] NumProfiles As Long*, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` | Returns the profiles associated with the referenced feature object. |
| `SetProfiles(NumProfiles As Long, [in,out] Profiles As SAFEARRAY(Object)*)` | `void` | Sets the profiles associated with the referenced feature object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyleByModel(WeldPartOrBeadModel As Object)` | [FaceStyle](../SolidEdgeFramework/FaceStyle.md) | Returns an object that describes the style of the referenced feature. |
