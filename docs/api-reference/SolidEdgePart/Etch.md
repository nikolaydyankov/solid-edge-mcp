<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Etch

## Etch

*dispinterface* · `{7EDD3A4F-99ED-40F1-BF30-6CB9F66687AD}`

An occurrence of a Etch feature in a Sheet Metal part.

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
| `LineWidth` | `Single` | read/write | Sets and returns the line width for the Etch object. |
| `StipplePattern` | `Long` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetColor([out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*)` | `void` | Gets the color for the Etch object. |
| `SetColor(fRed As Single, fGreen As Single, fBlue As Single)` | `void` | Sets the color for the Etch object. |
| `GetParentBodies([out] NumberOfBodies As Long*, [out] BodyArray As SAFEARRAY(Object)*)` | `void` | Gets the parent body of the Etch Entity. |
| `GetFaces([out] NumberOfFaces As Long*, [out] FaceArray As SAFEARRAY(Object)*)` | `void` | Gets the faces on which the etch lies. |
| `SetFaces(NumberOfFaces As Long, FaceArray As SAFEARRAY(Object)*)` | `void` | Sets the faces on which the etch lies. |
