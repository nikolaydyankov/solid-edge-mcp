<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartGrooveWeld

## PartGrooveWeld

*dispinterface* · `{EC9200BA-DEE9-4C70-BE83-4FB86FB13F38}`

Represents an occurrence of a Groove Weld in a Part document.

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
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `LabelWeldData` | [LabelWeldData*](LabelWeldData.md) | read-only | Returns a LabelWeldData object. |
| `TopCapMethod` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Returns the top cap method of the part weldment feature. |
| `BottomCapMethod` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Returns the bottom cap method of the part weldment feature. |
| `StartCapMethod` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Returns the start cap method of the part weldment feature. |
| `EndCapMethod` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Returns the end cap method of the part weldment feature. |
| `StartOffsetValue` | `Double` | read/write | start offset value of the feature. |
| `EndOffsetValue` | `Double` | read/write | end offset value of the feature. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
