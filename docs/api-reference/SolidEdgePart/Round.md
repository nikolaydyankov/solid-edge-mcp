<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Round

## Round

*dispinterface* · `{224FD16A-A413-11CE-818E-0800363A1E02}`

A material treatment to an existing edge or set of edges.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `EdgeSetCount` | `Long` | read-only | Returns the number of edges to which the referenced Round feature applies. |
| `RoundType(EdgeSetIndex As Long)` *(hidden)* | [RoundTypeConstants](enums.md#roundtypeconstants) | read-only | Returns the type of radii used in the referenced object for a specified edge. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `RadiusType(EdgeSetIndex As Long)` | [RoundTypeConstants](enums.md#roundtypeconstants) | read-only | Returns the radius type for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `BlendShape` | [BlendShapeConstants](enums.md#blendshapeconstants) | read/write | Specifies the blend shape. |
| `BlendShapeValue` | `Double` | read/write | Specifies the blend shape value. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetConstantRadii([out] ConstantRadiiCount As Long*, [in,out] ConstantRadii As SAFEARRAY(Double)*)` | `void` | Returns the number of constant radii and the values of those radii for the specified Round object. |
| `SetConstantRadii(ConstantRadiiCount As Long, ConstantRadii As SAFEARRAY(Double)*)` | `void` | Sets the number of constant radii and the values of those radii for the specified Round object. |
| `GetVariableRadii([out] VariableRadiiCount As Long*, [in,out] VariableRadii As SAFEARRAY(Double)*)` | `void` | Returns the number of variable radii and the values of those radii for the specified Round object. |
| `SetVariableRadii(VariableRadiiCount As Long, VariableRadii As SAFEARRAY(Double)*)` | `void` | Sets the number of variable radii and the values of those radii for the specified Round object. |
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetTopologyParents([out] NumTopologyParents As Long*, [in,out] TopologyParents As SAFEARRAY(Object)*)` | `void` |  |
