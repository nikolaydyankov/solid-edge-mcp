<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / IntersectSurface

## IntersectSurface

*dispinterface* · `{A80009AA-9D62-4E98-A653-18119EBD146F}`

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

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetEdgesToExtend([out] NumberOfEdges As Long*, [in,out] EdgesArray As SAFEARRAY(Object)*)` | `void` |  |
| `PutEdgesToExtend(NumberOfEdges As Long, [in,out] EdgesArray As SAFEARRAY(Object)*)` | `void` |  |
| `GetStitchOption()` | `Boolean` |  |
| `PutStitchOption(stitch As Boolean)` | `void` |  |
| `GetHealOption()` | `Boolean` |  |
| `PutHealOption(Heal As Boolean)` | `void` |  |
| `GetStitchTolerance()` | `Double` |  |
| `PutStitchTolerance(stitchTolerance As Double)` | `void` |  |
| `GetExtendType()` | [ExtendSurfaceExtentTypeConstants](enums.md#extendsurfaceextenttypeconstants) |  |
| `PutExtendType(ExtendType As ExtendSurfaceExtentTypeConstants)` | `void` |  |
