<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldPatterns

## WeldPatterns

*dispinterface* · `{3F1B4A1F-E8A1-11D4-BB96-00C04F79BEA5}`

Represents a collection of WeldPattern objects.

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
| `Item(index As Variant)` | [WeldPattern*](WeldPattern.md) | The items in a collection. |
| `Add(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object)*, Profile As Profile*, PatternType As PatternTypeConstants)` | [WeldPattern*](WeldPattern.md) | Adds an occurrence of the referenced object. |
| `AddByCurve(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object)*, PatternType As PatternTypeConstants, NumberOfCurves1 As Long, Curves1 As SAFEARRAY(Object)*, AnchorPointForCurves1 As Object, AnchorSideForCurves1 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves1 As Double, PatternOffsetTypeForCurves1 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves1 As Long, OccurrenceSpacingForCurves1 As Double, NumberOfCurves2 As Long, Curves2 As SAFEARRAY(Object)*, AnchorPointForCurves2 As Object, AnchorSideForCurves2 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves2 As Double, PatternOffsetTypeForCurves2 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves2 As Long, OccurrenceSpacingForCurves2 As Double, TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object, [FutureUse1 As Variant], [FutureUse2 As Variant], [FutureUse3 As Variant])` | [WeldPattern*](WeldPattern.md) | Adds an occurrence using patterning along curves to the referenced collection object. |
| `AddByCurveEx(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object)*, PatternType As PatternTypeConstants, NumberOfCurves1 As Long, Curves1 As SAFEARRAY(Object)*, AnchorPointForCurves1 As Object, AnchorSideForCurves1 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves1 As Double, PatternOffsetTypeForCurves1 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves1 As Long, OccurrenceSpacingForCurves1 As Double, NumberOfCurves2 As Long, Curves2 As SAFEARRAY(Object)*, AnchorPointForCurves2 As Object, AnchorSideForCurves2 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves2 As Double, PatternOffsetTypeForCurves2 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves2 As Long, OccurrenceSpacingForCurves2 As Double, TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object, lSkipCount As Long, [FutureUse2 As Variant], [FutureUse3 As Variant])` | [WeldPattern*](WeldPattern.md) | Adds an occurrence using patterning along curves to the referenced collection object using the specified skip count. |
