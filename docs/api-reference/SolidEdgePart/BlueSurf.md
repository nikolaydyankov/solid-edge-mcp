<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BlueSurf

## BlueSurf

*dispinterface* · `{0D131493-16F2-4EE8-B226-B650E6C6C7BC}`

Represents an occurrence of a curve created from existing sections or part edges.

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
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `EndCapsStatus` | `Boolean` | read/write |  |
| `Periodic` | `Boolean` | read/write |  |
| `SectionStartTangentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `SectionEndTangentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `GuideStartTangentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `GuideEndTangentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `DropParents()` | `void` | Removes associative connection with parents, so that it can not edited or recomputed. |
| `GetCrossSections([out] NumCrossSections As Long*, [in,out] CrossSections As SAFEARRAY(Object)*)` | `void` |  |
| `SetCrossSections(NumCrossSections As Long, [in,out] CrossSections As SAFEARRAY(Object)*)` | `void` |  |
| `GetGuides([out] NumGuides As Long*, [in,out] Guides As SAFEARRAY(Object)*)` | `void` |  |
| `SetGuides(NumGuides As Long, [in,out] Guides As SAFEARRAY(Object)*)` | `void` |  |
| `SetOrigins(NumSections As Long, Origins As SAFEARRAY(Object)*)` | `void` |  |
| `InsertSketch(InsertSketchPlane As RefPlane*)` | `void` |  |
| `GetStartSectionTangentData([out] NumVertices As Long*, [in,out] Vertices As SAFEARRAY(Object)*, [in,out] Magnitudes As SAFEARRAY(Double)*)` | `void` |  |
| `SetStartSectionTangentData(NumVertices As Long, [in,out] Vertices As SAFEARRAY(Object)*, [in,out] Magnitudes As SAFEARRAY(Double)*)` | `void` |  |
| `GetEndSectionTangentData([out] NumVertices As Long*, [in,out] Vertices As SAFEARRAY(Object)*, [in,out] Magnitudes As SAFEARRAY(Double)*)` | `void` |  |
| `SetEndSectionTangentData(NumVertices As Long, [in,out] Vertices As SAFEARRAY(Object)*, [in,out] Magnitudes As SAFEARRAY(Double)*)` | `void` |  |
| `GetStartGuideTangentData([out] NumVertices As Long*, [in,out] Vertices As SAFEARRAY(Object)*, [in,out] Magnitudes As SAFEARRAY(Double)*)` | `void` |  |
| `SetStartGuideTangentData(NumVertices As Long, [in,out] Vertices As SAFEARRAY(Object)*, [in,out] Magnitudes As SAFEARRAY(Double)*)` | `void` |  |
| `GetEndGuideTangentData([out] NumVertices As Long*, [in,out] Vertices As SAFEARRAY(Object)*, [in,out] Magnitudes As SAFEARRAY(Double)*)` | `void` |  |
| `SetEndGuideTangentData(NumVertices As Long, [in,out] Vertices As SAFEARRAY(Object)*, [in,out] Magnitudes As SAFEARRAY(Double)*)` | `void` |  |
