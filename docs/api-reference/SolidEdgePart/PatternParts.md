<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PatternParts

## PatternParts

*dispinterface* · `{228DFECC-7053-4CB6-89C6-EC584299CD79}`

A collection of PatternPart objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [PatternPart*](PatternPart.md) | The items in a collection. |
| `Add(Profile As Profile*)` | [PatternPart*](PatternPart.md) | Adds an occurrence of the referenced object. |
| `AddByCurve(NumberOfCurves1 As Long, Curves1 As SAFEARRAY(Object)*, AnchorPointForCurves1 As Object, AnchorSideForCurves1 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves1 As Double, PatternOffsetTypeForCurves1 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves1 As Long, OccurrenceSpacingForCurves1 As Double, NumberOfCurves2 As Long, Curves2 As SAFEARRAY(Object)*, AnchorPointForCurves2 As Object, AnchorSideForCurves2 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves2 As Double, PatternOffsetTypeForCurves2 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves2 As Long, OccurrenceSpacingForCurves2 As Double, TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object, [FutureUse1 As Variant], [FutureUse2 As Variant], [FutureUse3 As Variant])` | [PatternPart*](PatternPart.md) | Adds an occurrence using patterning along curves to the referenced collection object. |
| `AddPatternByTable(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object), CoordinateSystem As Object, PatternType As PatternTypeConstants, PatternMethod As PatternOffsetTypeConstants, EnumReferenceTypeForFromPtOption As ReferencePointTypeEnumForFromPointOption, KeyPointForFromPointOption As Object, AngleUnitType As UnitOfMeasureAngleReadoutConstants, DistanceUnitType As UnitOfMeasureLengthReadoutConstants, InputExcelPath As String, SuppressDirection As PatternCurveAnchorSideConstants, bIsLink As Boolean, EnumRefPtTypeForToPtOption As ReferencePointTypeEnumForToPointOption, KeyPointForToPointOption As Object)` | [PatternPart*](PatternPart.md) |  |
| `AddDuplicate(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object), FromReference As Object, NumberOfInstanceRefs As Long, InstanceRefsArray As SAFEARRAY(Object), PatternType As PatternTypeConstants)` | [PatternPart*](PatternPart.md) |  |
| `AddByCurveEx(NumberOfCurves1 As Long, Curves1 As SAFEARRAY(Object)*, AnchorPointForCurves1 As Object, AnchorSideForCurves1 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves1 As Double, PatternOffsetTypeForCurves1 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves1 As Long, OccurrenceSpacingForCurves1 As Double, NumberOfCurves2 As Long, Curves2 As SAFEARRAY(Object)*, AnchorPointForCurves2 As Object, AnchorSideForCurves2 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves2 As Double, PatternOffsetTypeForCurves2 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves2 As Long, OccurrenceSpacingForCurves2 As Double, TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object, lSkipCount As Long, [FutureUse2 As Variant], [FutureUse3 As Variant])` | [PatternPart*](PatternPart.md) | Adds an occurrence using patterning along curves to the referenced collection object using the specified skip count. |
| `AddByFill(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object), NumberOfRegionProfiles As Long, RegionProfileArray As SAFEARRAY(Object), FillPatternMethod As FillPatternMethodConstants, XDirectionSpacing As Double, YDirectionSpacingOrAngle As Double, StaggerComplexLinearOffset As Double, OrientVectorAngle As Double, CenterOrientOn As Boolean, CenterOrientAngle As Double, RegionOffset As Double, UseOccurrenceFootprint As Boolean, AllowBoundaryTouching As Boolean)` | [PatternPart*](PatternPart.md) |  |
