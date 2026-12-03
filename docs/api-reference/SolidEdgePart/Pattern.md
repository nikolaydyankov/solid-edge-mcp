<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Pattern

## Pattern

*dispinterface* · `{7F943B18-4EB5-11D2-A479-080036ECF202}`

An occurrence of a Pattern feature in a Part of Sheet Metal document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Profile` | [Profile*](Profile.md) | read-only | Sets and returns the Profile object used to construct the referenced feature object. |
| `NumberOfOccurrences` | `Long` | read-only | Returns the number of occurrences of the referenced pattern. |
| `NumberOfInputFeatures` | `Long` | read-only | Returns the number of input features for the referenced pattern. |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `PatternPlane` | `Object` | read-only | Returns the PatternPlane object for the referenced object. |
| `Transforms` | `Variant` | read-only | Returns a read-only variant. |
| `OccurrenceIndex(Feature As Object)` | `Long` | read-only | Returns the index for the feature occurrence for the referenced object. |
| `PatternType` | [PatternTypeConstants](enums.md#patterntypeconstants) | read-only | Sets and returns the pattern to apply to the referenced Pattern object. |
| `OccurrenceFaces(index As Long, FaceType As FeatureTopologyQueryTypeConstants, [FutureUse1 As Variant], [FutureUse2 As Variant])` | `Object` | read-only | Returns the faces that belong to an occurrence of the referenced Pattern object. |
| `OccurrenceEdges(index As Long, EdgeType As FeatureTopologyQueryTypeConstants, [FutureUse1 As Variant], [FutureUse2 As Variant])` | `Object` | read-only | Returns the edges that belong to an occurrence of the referenced Pattern object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `ReferenceOccurrence` | `Long` | read/write | Sets and returns the pattern occurrence that serves as the reference occurrence. |
| `Suppressed(Occurrence As Long)` | `Boolean` | read/write | Specifies whether or not the referenced pattern object is suppressed. |
| `PatternMethod` | [PatternOffsetTypeConstants](../SolidEdgeFrameworkSupport/enums.md#patternoffsettypeconstants) | read-only |  |
| `PatternDirection` | [PatternCurveAnchorSideConstants](enums.md#patterncurveanchorsideconstants) | read/write |  |
| `FillPatternMethod` | [FillPatternMethodConstants](enums.md#fillpatternmethodconstants) | read-only |  |
| `ArcPattern` | `Boolean` | read/write |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `SkipCount` | `Long` | read/write | Sets and returns the Skip count for pattern along curve using chord length. |
| `UseOccurrenceFootprint` | `Boolean` | read/write | Fill pattern Use Occurrence Footprint |
| `AllowBoundaryTouching` | `Boolean` | read/write | Fill pattern Allow Boundary Touching |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetInputFeatures([in,out] InputFeatures As SAFEARRAY(Object)*)` | `void` | Returns the input feature for the referenced feature. |
| `GetOccurrence(Occurrence As Long, [in,out] Features As SAFEARRAY(Object)*)` | `void` | Returns the collection of occurrences for the referenced pattern. |
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetCurve1Curves([out] NumberOfCurves As Long*, [in,out] Curves As SAFEARRAY(Object)*, [out] AnchorPoint As Object*)` | `void` | Returns curve data for the select curve. |
| `GetCurve1Data([out] AnchorSide As PatternCurveAnchorSideConstants*, [out] AnchorAtDistance As Double*, [out] PatternType As PatternOffsetTypeConstants*, [out] NumberOfOccurrences As Long*, [out] OccurrenceSpacing As Double*)` | `void` | Returns data parameters for the select curve. |
| `SetCurve1Curves(NumberOfCurves As Long, Curves As SAFEARRAY(Object)*, AnchorPoint As Object)` | `void` | Sets curve data for the select curve. |
| `SetCurve1Data(AnchorSide As PatternCurveAnchorSideConstants, AnchorAtDistance As Double, PatternType As PatternOffsetTypeConstants, NumberOfOccurrences As Long, OccurrenceSpacing As Double)` | `void` | Sets data parameters for the select curve. |
| `GetCurve2Curves([out] NumberOfCurves As Long*, [in,out] Curves As SAFEARRAY(Object)*, [out] AnchorPoint As Object*)` | `void` | Returns curve data for the path curve. |
| `GetCurve2Data([out] AnchorSide As PatternCurveAnchorSideConstants*, [out] AnchorAtDistance As Double*, [out] PatternType As PatternOffsetTypeConstants*, [out] NumberOfOccurrences As Long*, [out] OccurrenceSpacing As Double*)` | `void` | Returns data parameters for the path curve. |
| `SetCurve2Curves(NumberOfCurves As Long, Curves As SAFEARRAY(Object)*, AnchorPoint As Object)` | `void` | Sets curve data for the path curve. |
| `SetCurve2Data(AnchorSide As PatternCurveAnchorSideConstants, AnchorAtDistance As Double, PatternType As PatternOffsetTypeConstants, NumberOfOccurrences As Long, OccurrenceSpacing As Double)` | `void` | Sets data parameters for the path curve. |
| `GetTransformType([out] TransformType As PatternTransformTypeConstants*, [out] TransformRotateType As PatternTransformRotateTypeConstants*, TransformPlaneOrSurface As Object*)` | `void` | Returns transformation type. |
| `SetTransformType(TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object)` | `void` | Sets transformation type. |
| `InsertOccurrence(OccurrencePoint As Object, OccurrenceAtDistance As Double)` | `void` | Inserts a pattern occurrence. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetRectangularPatternData([out] PatternMethod As PatternOffsetTypeConstants*, [out] XDirectionCount As Long*, [out] YDirectionCount As Long*, [out] XDirectionSpacing As Double*, [out] YDirectionSpacing As Double*, [out] RectangleAngle As Double*)` | `void` |  |
| `SetRectangularPatternData(PatternMethod As PatternOffsetTypeConstants, XDirectionCount As Long, YDirectionCount As Long, XDirectionSpacing As Double, YDirectionSpacing As Double, RectangleAngle As Double)` | `void` |  |
| `GetCircularPatternData([out] PatternMethod As PatternOffsetTypeConstants*, [out] RadialCount As Long*, [out] AngleSpacing As Double*)` | `void` |  |
| `SetCircularPatternData(PatternMethod As PatternOffsetTypeConstants, RadialCount As Long, AngleSpacing As Double)` | `void` |  |
| `GetFillRegionProfiles([out] NumberOfRegionProfiles As Long*, [in,out] RegionProfileArray As SAFEARRAY(Object)*)` | `void` |  |
| `SetFillRegionProfiles(NumberOfRegionProfiles As Long, RegionProfileArray As SAFEARRAY(Object))` | `void` |  |
| `GetFillPatternData([out] PatternMethod As FillPatternMethodConstants*, [out] XDirectionSpacing As Double*, [out] YDirectionSpacingOrAngle As Double*, [out] StaggerComplexLinearOffset As Double*, [out] OrientVectorAngle As Double*, [out] CenterOrientOn As Boolean*, [out] CenterOrientAngle As Double*, [out] RegionOffset As Double*)` | `void` |  |
| `SetFillPatternData(PatternMethod As FillPatternMethodConstants, XDirectionSpacing As Double, YDirectionSpacingOrAngle As Double, StaggerComplexLinearOffset As Double, OrientVectorAngle As Double, CenterOrientOn As Boolean, CenterOrientAngle As Double, RegionOffset As Double)` | `void` |  |
| `GetSuppressRegionProfiles([out] NumberOfRegionProfiles As Long*, [in,out] RegionProfileArray As SAFEARRAY(Object)*, [out] SuppressWhichSide As SuppressRegionsConstants*)` | `void` |  |
| `SetSuppressRegionProfiles(NumberOfRegionProfiles As Long, RegionProfileArray As SAFEARRAY(Object), SuppressWhichSide As SuppressRegionsConstants)` | `void` |  |
| `GetOriginPosition([in,out] OriginPoint As SAFEARRAY(Double)*)` | `void` |  |
| `SetOriginPosition(OriginPoint As SAFEARRAY(Double))` | `void` |  |
| `GetAxisPosition([in,out] AxisPoint As SAFEARRAY(Double)*)` | `void` |  |
| `SetAxisPosition(AxisPoint As SAFEARRAY(Double))` | `void` |  |
| `AddToPattern(NumberOfFeatures As Long, FeaturesArray As SAFEARRAY(Object), OccurrenceIndex As Long)` | `void` |  |
| `GetPatternByTableData([out] NumberOfFeatures As Long*, [in,out] FeatureArray As SAFEARRAY(Object)*, [out] CoordinateSystem As Object*, [out] PatternMethod As PatternOffsetTypeConstants*, [out] EnumReferenceTypeForFromPtOption As ReferencePointTypeEnumForFromPointOption*, [out] KeyPointForFromPointOption As Object*, [out] AngleUnitType As UnitOfMeasureAngleReadoutConstants*, [out] DistanceUnitType As UnitOfMeasureLengthReadoutConstants*, [out] InputExcelPath As String*, [out] SuppressDirection As PatternCurveAnchorSideConstants*, [out] bIsLink As Boolean*, [out] EnumRefPtTypeForToPtOption As ReferencePointTypeEnumForToPointOption*, [out] KeyPointForToPointOption As Object*)` | `void` |  |
| `SetPatternByTableData(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object), CoordinateSystem As Object, PatternMethod As PatternOffsetTypeConstants, EnumReferenceTypeForFromPtOption As ReferencePointTypeEnumForFromPointOption, KeyPointForFromPointOption As Object, AngleUnitType As UnitOfMeasureAngleReadoutConstants, DistanceUnitType As UnitOfMeasureLengthReadoutConstants, InputExcelPath As String, SuppressDirection As PatternCurveAnchorSideConstants, EnumRefPtTypeForToPtOption As ReferencePointTypeEnumForToPointOption, KeyPointForToPointOption As Object)` | `void` |  |
| `GetDuplicateData([out] NumberOfFeatures As Long*, [in,out] FeatureArray As SAFEARRAY(Object)*, [out] FromReference As Object*, [out] NumberOfInstanceRefs As Long*, [in,out] InstanceRefsArray As SAFEARRAY(Object)*)` | `void` |  |
| `SetDuplicateData(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object), FromReference As Object, NumberOfInstanceRefs As Long, InstanceRefsArray As SAFEARRAY(Object), PatternType As PatternTypeConstants)` | `void` |  |
