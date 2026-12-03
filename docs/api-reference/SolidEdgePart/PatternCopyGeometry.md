<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PatternCopyGeometry

## PatternCopyGeometry

*dispinterface* · `{03DFF929-FCCF-440B-94E8-14C59AAC9D39}`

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
| `Profile` | [Profile*](Profile.md) | read-only | Sets and returns the Profile object used to construct the referenced feature object. |
| `NumberOfOccurrences` | `Long` | read-only |  |
| `PatternPlane` | `Object` | read-only |  |
| `Transforms` | `Variant` | read-only |  |
| `OccurrenceFaces(index As Long, FaceType As FeatureTopologyQueryTypeConstants, [FutureUse1 As Variant], [FutureUse2 As Variant])` | `Object` | read-only |  |
| `OccurrenceEdges(index As Long, EdgeType As FeatureTopologyQueryTypeConstants, [FutureUse1 As Variant], [FutureUse2 As Variant])` | `Object` | read-only |  |
| `ReferenceOccurrence` | `Long` | read/write |  |
| `Suppressed(Occurrence As Long)` | `Boolean` | read/write | Specifies whether or not the referenced pattern object is suppressed. |
| `SkipCount` | `Long` | read/write |  |
| `FillPatternMethod` | [FillPatternMethodConstants](enums.md#fillpatternmethodconstants) | read-only |  |
| `UseOccurrenceFootprint` | `Boolean` | read/write | Fill pattern Use Occurrence Footprint |
| `AllowBoundaryTouching` | `Boolean` | read/write | Fill pattern Allow Boundary Touching |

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
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `GetEntities([out] NumberofEntities As Long*, [in,out] Entities As SAFEARRAY(Object)*)` | `void` |  |
| `SetEntities(NumberofEntities As Long, [in,out] Entities As SAFEARRAY(Object)*)` | `void` |  |
| `GetCurve1Curves([out] NumberOfCurves As Long*, [in,out] Curves As SAFEARRAY(Object)*, [out] AnchorPoint As Object*)` | `void` |  |
| `GetCurve1Data([out] AnchorSide As PatternCurveAnchorSideConstants*, [out] AnchorAtDistance As Double*, [out] PatternType As PatternOffsetTypeConstants*, [out] NumberOfOccurrences As Long*, [out] OccurrenceSpacing As Double*)` | `void` |  |
| `SetCurve1Curves(NumberOfCurves As Long, Curves As SAFEARRAY(Object)*, AnchorPoint As Object)` | `void` |  |
| `SetCurve1Data(AnchorSide As PatternCurveAnchorSideConstants, AnchorAtDistance As Double, PatternType As PatternOffsetTypeConstants, NumberOfOccurrences As Long, OccurrenceSpacing As Double)` | `void` |  |
| `GetCurve2Curves(NumberOfCurves As Long*, [out] Curves As SAFEARRAY(Object)*, [out] AnchorPoint As Object*)` | `void` |  |
| `GetCurve2Data([out] AnchorSide As PatternCurveAnchorSideConstants*, [out] AnchorAtDistance As Double*, [out] PatternType As PatternOffsetTypeConstants*, [out] NumberOfOccurrences As Long*, [out] OccurrenceSpacing As Double*)` | `void` |  |
| `SetCurve2Curves(NumberOfCurves As Long, Curves As SAFEARRAY(Object)*, AnchorPoint As Object)` | `void` |  |
| `SetCurve2Data(AnchorSide As PatternCurveAnchorSideConstants, AnchorAtDistance As Double, PatternType As PatternOffsetTypeConstants, NumberOfOccurrences As Long, OccurrenceSpacing As Double)` | `void` |  |
| `GetTransformType([out] TransformType As PatternTransformTypeConstants*, [out] TransformRotateType As PatternTransformRotateTypeConstants*, TransformPlaneOrSurface As Object*)` | `void` |  |
| `SetTransformType(TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object)` | `void` |  |
| `InsertOccurrence(OccurrencePoint As Object, OccurrenceAtDistance As Double)` | `void` |  |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetDuplicateData([out] FromReference As Object*, [out] NumberOfInstanceRefs As Long*, [in,out] InstanceRefsArray As SAFEARRAY(Object)*)` | `void` |  |
| `SetDuplicateData(FromReference As Object, NumberOfInstanceRefs As Long, InstanceRefsArray As SAFEARRAY(Object))` | `void` |  |
| `SetPatternByTableData(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object), CoordinateSystem As Object, EnumReferenceTypeForFromPtOption As ReferencePointTypeEnumForFromPointOption, KeyPointForFromPointOption As Object, AngleUnitType As UnitOfMeasureAngleReadoutConstants, DistanceUnitType As UnitOfMeasureLengthReadoutConstants, InputExcelPath As String, SuppressDirection As PatternCurveAnchorSideConstants, EnumRefPtTypeForToPtOption As ReferencePointTypeEnumForToPointOption, KeyPointForToPointOption As Object)` | `void` |  |
| `GetPatternByTableData([out] NumberOfFeatures As Long*, [in,out] FeatureArray As SAFEARRAY(Object)*, [out] CoordinateSystem As Object*, [out] EnumReferenceTypeForFromPtOption As ReferencePointTypeEnumForFromPointOption*, [out] KeyPointForFromPointOption As Object*, [out] AngleUnitType As UnitOfMeasureAngleReadoutConstants*, [out] DistanceUnitType As UnitOfMeasureLengthReadoutConstants*, [out] InputExcelPath As String*, [out] SuppressDirection As PatternCurveAnchorSideConstants*, [out] bIsLink As Boolean*, [out] EnumRefPtTypeForToPtOption As ReferencePointTypeEnumForToPointOption*, [out] KeyPointForToPointOption As Object*)` | `void` |  |
| `GetFillRegionProfiles([out] NumberOfRegionProfiles As Long*, [in,out] RegionProfileArray As SAFEARRAY(Object)*)` | `void` |  |
| `SetFillRegionProfiles(NumberOfRegionProfiles As Long, RegionProfileArray As SAFEARRAY(Object))` | `void` |  |
| `GetFillPatternData([out] PatternMethod As FillPatternMethodConstants*, [out] XDirectionSpacing As Double*, [out] YDirectionSpacingOrAngle As Double*, [out] StaggerComplexLinearOffset As Double*, [out] OrientVectorAngle As Double*, [out] CenterOrientOn As Boolean*, [out] CenterOrientAngle As Double*, [out] RegionOffset As Double*)` | `void` |  |
| `SetFillPatternData(PatternMethod As FillPatternMethodConstants, XDirectionSpacing As Double, YDirectionSpacingOrAngle As Double, StaggerComplexLinearOffset As Double, OrientVectorAngle As Double, CenterOrientOn As Boolean, CenterOrientAngle As Double, RegionOffset As Double)` | `void` |  |
| `GetOriginPosition([in,out] OriginPoint As SAFEARRAY(Double)*)` | `void` |  |
| `SetOriginPosition(OriginPoint As SAFEARRAY(Double))` | `void` |  |
