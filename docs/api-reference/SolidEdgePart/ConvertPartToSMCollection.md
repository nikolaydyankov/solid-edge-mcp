<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ConvertPartToSMCollection

## ConvertPartToSMCollection

*dispinterface* · `{EBF9FD85-6FE8-4802-8B4C-D7D1FBBCD6E7}`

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
| `Item(index As Variant)` | [ConvertPartToSM*](ConvertPartToSM.md) | The items in a collection. |
| `Add(NumberOfEdgesAndFaces As Long, EdgesAndFaces As SAFEARRAY(Object)*, NumberOfRipEdges As Long, RipEdges As SAFEARRAY(Object)*, NumberOfRipVertices As Long, RipVertices As SAFEARRAY(Object)*, Thickness As Double, ThickenDirection As FeaturePropertyConstants, RipGap As Double, InsideBendRadius As Double, BRType As FeaturePropertyConstants, BRDepth As Double, BRWidth As Double, NeutralFactor As Double, CornerClosureType As FeaturePropertyConstants, OverlapRatio As Double, FlipClosureOrder As Boolean, CornerTreatmentType As FeaturePropertyConstants, CornerTreatmentDiameter As Double, Offset As Double, KeepParentBody As Boolean, RemoveInternalLoops As Boolean)` | [ConvertPartToSM*](ConvertPartToSM.md) | Adds an occurrence of the referenced object. |
| `AddByBendDeductionOrBendAllowance(NumberOfEdgesAndFaces As Long, EdgesAndFaces As SAFEARRAY(Object)*, NumberOfRipEdges As Long, RipEdges As SAFEARRAY(Object)*, NumberOfRipVertices As Long, RipVertices As SAFEARRAY(Object)*, Thickness As Double, ThickenDirection As FeaturePropertyConstants, RipGap As Double, InsideBendRadius As Double, BRType As FeaturePropertyConstants, BRDepth As Double, BRWidth As Double, NeutralFactor As Double, CornerClosureType As FeaturePropertyConstants, OverlapRatio As Double, FlipClosureOrder As Boolean, CornerTreatmentType As FeaturePropertyConstants, CornerTreatmentDiameter As Double, Offset As Double, KeepParentBody As Boolean, RemoveInternalLoops As Boolean, [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [ConvertPartToSM*](ConvertPartToSM.md) | Creates the feature, optionally, using the specified Bend Deduction or Bend Allowance |
