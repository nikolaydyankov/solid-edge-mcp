<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyPatterns

## AssemblyPatterns

*dispinterface* · `{402DF72E-E673-11D4-BBD4-00C04F72E273}`

Represents a collection of AssemblyPattern objects.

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
| `Item(Index As Variant)` | [AssemblyPattern*](AssemblyPattern.md) | The items in a collection. |
| `Find(PatternName As String)` | [AssemblyPattern*](AssemblyPattern.md) | Finds the specified pattern name. |
| `Delete(PatternName As String)` | `void` | Deletes the referenced object. |
| `Drop(PatternName As String)` | `void` | Converts the referenced object to lower-order elements.  For example, converts Rectangle2d objects to four end-point connected, perpendicularly constrained lines. |
| `Create(PatternName As String, MasterOccurrences As SAFEARRAY(Object)*, FeaturePattern As Object, ReferenceFeature As Object)` *(hidden)* | [AssemblyPattern*](AssemblyPattern.md) | Creates inputs. |
| `CreateAlongCurve(NumberOfMasters As Long, MasterOccs As SAFEARRAY(Object)*, NumberOfCurves1 As Long, Curves1 As SAFEARRAY(Object)*, AnchorPointForCurves1 As Object, AnchorSideForCurves1 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves1 As Double, PatternOffsetTypeForCurves1 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves1 As Long, OccurrenceSpacingForCurves1 As Double, NumberOfCurves2 As Long, Curves2 As SAFEARRAY(Object)*, AnchorPointForCurves2 As Object, AnchorSideForCurves2 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves2 As Double, PatternOffsetTypeForCurves2 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves2 As Long, OccurrenceSpacingForCurves2 As Double, TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object, bstrName As String, [FutureUse1 As Variant], [FutureUse2 As Variant], [FutureUse3 As Variant])` *(hidden)* | [AssemblyPattern*](AssemblyPattern.md) | Creates a pattern along curve. |
| `CreateDuplicate(PatternName As String, NumberOfMasters As Long, MasterOccurrences As SAFEARRAY(Object)*, FromOccurrence As Object, NumberOfToOccurrences As Long, ToOccurrences As SAFEARRAY(Object)*)` *(hidden)* | [AssemblyPattern*](AssemblyPattern.md) | Creates a duplicate pattern |
| `CreateAlongCurveEx(NumberOfMasters As Long, MasterOccs As SAFEARRAY(Object)*, NumberOfCurves1 As Long, Curves1 As SAFEARRAY(Object)*, AnchorPointForCurves1 As Object, AnchorSideForCurves1 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves1 As Double, PatternOffsetTypeForCurves1 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves1 As Long, OccurrenceSpacingForCurves1 As Double, NumberOfCurves2 As Long, Curves2 As SAFEARRAY(Object)*, AnchorPointForCurves2 As Object, AnchorSideForCurves2 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves2 As Double, PatternOffsetTypeForCurves2 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves2 As Long, OccurrenceSpacingForCurves2 As Double, TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object, bstrName As String, lSkipCount As Long, [FutureUse2 As Variant], [FutureUse3 As Variant])` *(hidden)* | [AssemblyPattern*](AssemblyPattern.md) | Creates a pattern along curve by specifying the skip count |
| `CreateEx(PatternName As String, SourceOccurrences As SAFEARRAY(Object)*, FeaturePattern As Object, ReferenceFeature As Object)` | [AssemblyPattern*](AssemblyPattern.md) | Creates inputs. |
| `CreateAlongCurveEx2(NumberOfSources As Long, SourceOccs As SAFEARRAY(Object)*, NumberOfCurves1 As Long, Curves1 As SAFEARRAY(Object)*, AnchorPointForCurves1 As Object, AnchorSideForCurves1 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves1 As Double, PatternOffsetTypeForCurves1 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves1 As Long, OccurrenceSpacingForCurves1 As Double, NumberOfCurves2 As Long, Curves2 As SAFEARRAY(Object)*, AnchorPointForCurves2 As Object, AnchorSideForCurves2 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves2 As Double, PatternOffsetTypeForCurves2 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves2 As Long, OccurrenceSpacingForCurves2 As Double, TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object, bstrName As String, [FutureUse1 As Variant], [FutureUse2 As Variant], [FutureUse3 As Variant])` | [AssemblyPattern*](AssemblyPattern.md) | Creates a pattern along curve. |
| `CreateDuplicateEx(PatternName As String, NumberOfSources As Long, SourceOccurrences As SAFEARRAY(Object)*, FromOccurrence As Object, NumberOfToOccurrences As Long, ToOccurrences As SAFEARRAY(Object)*)` | [AssemblyPattern*](AssemblyPattern.md) | Creates a duplicate pattern |
| `CreateAlongCurveEx3(NumberOfSources As Long, SourceOccs As SAFEARRAY(Object)*, NumberOfCurves1 As Long, Curves1 As SAFEARRAY(Object)*, AnchorPointForCurves1 As Object, AnchorSideForCurves1 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves1 As Double, PatternOffsetTypeForCurves1 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves1 As Long, OccurrenceSpacingForCurves1 As Double, NumberOfCurves2 As Long, Curves2 As SAFEARRAY(Object)*, AnchorPointForCurves2 As Object, AnchorSideForCurves2 As PatternCurveAnchorSideConstants, AnchorAtDistanceForCurves2 As Double, PatternOffsetTypeForCurves2 As PatternOffsetTypeConstants, NumberOfOccurrencesForCurves2 As Long, OccurrenceSpacingForCurves2 As Double, TransformType As PatternTransformTypeConstants, TransformRotateType As PatternTransformRotateTypeConstants, TransformPlaneOrSurface As Object, bstrName As String, lSkipCount As Long, [FutureUse2 As Variant], [FutureUse3 As Variant])` | [AssemblyPattern*](AssemblyPattern.md) | Creates a pattern along curve by specifying the skip count |
