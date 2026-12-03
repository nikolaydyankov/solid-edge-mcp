<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Vent

## Vent

*dispinterface* · `{D99769E6-409B-4775-8653-EF6B0794AF35}`

An occurrence of a Vent feature.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `RibThickness` | `Double` | read/write | Specifies the rib thickness. |
| `RibOffset` | `Double` | read/write | Specifies the distance the ribs are offset from the entrance surface. |
| `RibDepth` | `Double` | read/write | Specifies the rib depth. |
| `RibExtension` | `Double` | read/write | Specifies the distance the ribs extend past the exterior boundary. |
| `SparThickness` | `Double` | read/write | Specifies the spar thickness. |
| `SparOffset` | `Double` | read/write | Specifies the distance the spars are offset from the entrance surface. |
| `SparDepth` | `Double` | read/write | Specifies the spar depth. |
| `SparExtension` | `Double` | read/write | Specifies the distance the spars extend past the exterior boundary. |
| `ExtentType` | [VentExtentTypeConstants](enums.md#ventextenttypeconstants) | read/write | Sets and returns the extent type. |
| `ExtentSide` | [VentExtentSideConstants](enums.md#ventextentsideconstants) | read/write | Sets and returns the extent side. |
| `ExtentDepth` | `Double` | read/write | Sets and returns the extent depth. |
| `DraftEnabled` | `Boolean` | read/write | Specifies whether draft is enabled. |
| `DraftAngle` | `Double` | read/write | Specifies the draft angle. |
| `DraftFromOutsideEdges` | `Boolean` | read/write | Specifies how draft angle is measured for the referenced object. |
| `DraftSide` | [VentDraftSideConstants](enums.md#ventdraftsideconstants) | read/write | Specifies the draft side. |
| `RoundEnabled` | `Boolean` | read/write | Specifies whether rounding is enabled for the referenced object. |
| `RoundRadius` | `Double` | read/write | Specifies the round radius. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetBoundaryCurves([out] NumberOfBoundaryCurves As Long*, [in,out] BoundaryCurves As SAFEARRAY(Object)*)` | `void` | Returns the boundary curves for the referenced object. |
| `SetBoundaryCurves(NumberOfBoundaryCurves As Long, [in,out] BoundaryCurves As SAFEARRAY(Object)*)` | `void` | Sets the boundary curves for the referenced object. |
| `GetRibCurves([out] NumberOfRibCurves As Long*, [in,out] RibCurves As SAFEARRAY(Object)*)` | `void` | Returns the rib curves for the referenced object. |
| `SetRibCurves(NumberOfRibCurves As Long, [in,out] RibCurves As SAFEARRAY(Object)*)` | `void` | Sets the rib curves for the referenced object. |
| `GetSparCurves([out] NumberOfSparCurves As Long*, [in,out] SparCurves As SAFEARRAY(Object)*)` | `void` | Returns the spar curves. |
| `SetSparCurves(NumberOfSparCurves As Long, [in,out] SparCurves As SAFEARRAY(Object)*)` | `void` | Sets the spar curves. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
