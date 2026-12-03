<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldChamfer

## WeldChamfer

*dispinterface* · `{2C3367F5-64BD-11D4-BB3B-00C04F79BEA5}`

Represents an instance of a WeldChamfer feature in a Weldment model.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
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
| `ChamferType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read-only | Returns a constant that specifies how the referenced Chamfer object is defined. |
| `ChamferSetbackValue1` | `Double` | read/write | Sets and returns the distance for the first setback of the referenced Chamfer object. |
| `ChamferSetbackValue2` | `Double` | read/write | Sets and returns the distance for the second setack of the referenced Chamfer object. |
| `ChamferSetbackAngle` | `Double` | read-only | Returns the angle of the referenced Chamfer object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `GetRangeByModel(WeldPartOrBeadModel As Object, [out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the range of a part occurrence specified by an input model. |
| `GetInputModels([in,out] InputModels As SAFEARRAY(Object)*)` | `void` | Returns the objects that are input to the weldment feature. |
| `SetChamferReferenceFace(Face As Object)` | `void` | Sets the chamfer reference face. |
| `GetChamferReferenceFaceByModel(WeldPartOrBeadModel As Object)` | `Object` | Returns the chamfer reference face by model. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyleByModel(WeldPartOrBeadModel As Object)` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns an object that describes the style of the referenced feature. |
