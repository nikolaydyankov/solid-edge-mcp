<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SweptProtrusion

## SweptProtrusion

*dispinterface* · `{6CFB46C1-46AB-11D0-93F3-08003601E202}`

An occurrence of a Swept Protrusion feature in a Part document.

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
| `Profile` *(hidden)* | `Object` | read/write | Sets and returns the Profile object used to construct the referenced feature object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `LockAxis` | `Object` | read/write |  |
| `SectionAlignment` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `FaceMerge` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `FaceContinuity` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `MaintainCrossSectionGeometry` | `Long` | read/write | Maintain section geometry |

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
| `GetTraceCurves([out] NumTraceCurves As Long*, [in,out] TraceCurves As SAFEARRAY(Object)*)` | `void` | Returns the trace curves associated with the referenced feature object. |
| `SetTraceCurves(NumTraceCurves As Long, [in,out] TraceCurves As SAFEARRAY(Object)*)` | `void` | Sets the trace curves associated with the referenced feature object. |
| `GetCrossSections([out] NumCrossSections As Long*, [in,out] CrossSections As SAFEARRAY(Object)*)` | `void` | Returns the cross sections associated with the referenced feature object. |
| `SetCrossSections(NumCrossSections As Long, [in,out] CrossSections As SAFEARRAY(Object)*)` | `void` | Returns the cross sections associated with the referenced feature object. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetThinWallOptions([out] ThinWall As Boolean*, [out] AddEndCaps As Boolean*, [out] RemoveInsideMaterial As Boolean*, [out] Thickness As Double*, [out] ThicknessSide As FeaturePropertyConstants*)` | `void` | Gets thinwall options |
| `SetThinWallOptions(ThinWall As Boolean, AddEndCaps As Boolean, RemoveInsideMaterial As Boolean, Thickness As Double, ThicknessSide As FeaturePropertyConstants)` | `void` | Sets thinwall options |
