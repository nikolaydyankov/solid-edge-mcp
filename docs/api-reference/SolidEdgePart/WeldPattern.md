<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldPattern

## WeldPattern

*dispinterface* · `{3F1B4A21-E8A1-11D4-BB96-00C04F79BEA5}`

Represents a collection of weldment features to be patterned.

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
| `Profile` | [Profile*](Profile.md) | read-only | Sets and returns the Profile object used to construct the referenced feature object. |
| `NumberOfInputFeatures` | `Long` | read-only | Returns the number of input features for the referenced pattern. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `NumberOfOccurrences` | `Long` | read-only | Returns the number of occurrences of the referenced pattern. |
| `PatternPlane` | `Object` | read-only | Returns the PatternPlane object for the referenced object. |
| `Transforms` | `Variant` | read-only | Returns a read-only variant. |
| `ReferenceOccurrence` | `Long` | read/write | Sets and returns the pattern occurrence that serves as the reference occurrence. |
| `Suppressed(Occurrence As Long)` | `Boolean` | read/write | Specifies whether or not the referenced pattern object is suppressed. |
| `SkipCount` | `Long` | read/write | Sets and returns the Skip count for pattern along curve using chord length. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `GetInputFeatures([in,out] InputFeatures As SAFEARRAY(Object)*)` | `void` | Returns the input feature for the referenced feature. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `GetCurve1Curves([out] NumberOfCurves As Long*, [in,out] Curves As SAFEARRAY(Object)*, [out] AnchorPoint As Object*)` | `void` | Returns curve data for the select curve. |
| `GetCurve1Data([out] AnchorSide As PatternCurveAnchorSideConstants*, [out] AnchorAtDistance As Double*, [out] PatternType As PatternOffsetTypeConstants*, [out] NumberOfOccurrences As Long*, [out] OccurrenceSpacing As Double*)` | `void` | Returns data parameters for the select curve. |
| `SetCurve1Curves(NumberOfCurves As Long, Curves As SAFEARRAY(Object)*, AnchorPoint As Object)` | `void` | Sets curve data for the select curve. |
| `SetCurve1Data(AnchorSide As PatternCurveAnchorSideConstants, AnchorAtDistance As Double, PatternType As PatternOffsetTypeConstants, NumberOfOccurrences As Long, OccurrenceSpacing As Double)` | `void` | Sets data parameters for the select curve. |
| `GetCurve2Curves(NumberOfCurves As Long*, [out] Curves As SAFEARRAY(Object)*, [out] AnchorPoint As Object*)` | `void` | Returns curve data for the path curve. |
| `GetCurve2Data([out] AnchorSide As PatternCurveAnchorSideConstants*, [out] AnchorAtDistance As Double*, [out] PatternType As PatternOffsetTypeConstants*, [out] NumberOfOccurrences As Long*, [out] OccurrenceSpacing As Double*)` | `void` | Returns data parameters for the path curve. |
| `SetCurve2Curves(NumberOfCurves As Long, Curves As SAFEARRAY(Object)*, AnchorPoint As Object)` | `void` | Sets curve data for the path curve. |
| `SetCurve2Data(AnchorSide As PatternCurveAnchorSideConstants, AnchorAtDistance As Double, PatternType As PatternOffsetTypeConstants, NumberOfOccurrences As Long, OccurrenceSpacing As Double)` | `void` | Sets data parameters for the path curve. |
| `GetTransformType([out] TransformType As PatternTransformTypeConstants*, [out] TransformRotateType As PatternTransformRotateTypeConstants*, TransformPlaneOrSurface As Object*)` | `void` | Returns transformation type. |
| `SetTransformType(TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object)` | `void` | Sets transformation type. |
| `InsertOccurrence(OccurrencePoint As Object, OccurrenceAtDistance As Double)` | `void` | Inserts a pattern occurrence. |
