<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CloseCorner

## CloseCorner

*dispinterface* · `{F27F3880-BA91-11D2-BD85-08003641AB02}`

An occurrence of a CloseCorner feature in a Sheet Metal part.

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
| `TreatmentDiameter` | `Double` | read/write | Sets or returns the diameter of the circular bend relief of the referenced CloseCorner object. |
| `TreatmentType` | [CloseCornerFeatureConstants](enums.md#closecornerfeatureconstants) | read/write | Sets and returns the type of treatment for the referenced object. |
| `ClosureType` | [CloseCornerFeatureConstants](enums.md#closecornerfeatureconstants) | read/write | Sets and returns the closer type for the referenced CloseCorner object. |
| `CornerGap` | `Double` | read/write | Sets or returns the face gap distance of the referenced CloseCorner object. |
| `OverlapRatio` | `Double` | read/write | Sets or returns the overlap ratio of the referenced CloseCorner object. |
| `OffsetValue` | `Double` | read/write | Sets or returns the offset value of the referenced CloseCorner cutout. |
| `SquareSize` | `Double` | read/write | Sets or returns the square size of the referenced CloseCorner with square cutout treatment. |
| `CutAngle` | `Double` | read/write | Sets or returns the angle of the referenced CloseCorner with V-Shaped treatment. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |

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
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetTopologyParents([out] NumTopologyParents As Long*, [in,out] TopologyParents As SAFEARRAY(Object)*)` | `void` |  |
