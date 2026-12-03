<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Hems

## Hems

*dispinterface* · `{65F0FA75-E46E-4968-8005-CF3F4ED4E6CD}`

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
| `Item(index As Variant)` | [Hem*](Hem.md) |  |
| `Add(InputEdge As Object, HemType As HemFeatureConstants, BendRadius1 As Double, FlangeLength1 As Double, [BendSide As HemFeatureConstants], [BRType As HemFeatureConstants], [MiterType As HemFeatureConstants], [BendRadius2 As Double], [FlangeLength2 As Double], [SweepAngle As Double], [MiterAngle As Double], [BRWidth As Double], [BRLength As Double], [NeutralFactor As Double])` | [Hem*](Hem.md) | Adds an occurrence of the referenced object. |
| `AddByBendDeductionOrBendAllowance(InputEdge As Object, HemType As HemFeatureConstants, BendRadius1 As Double, FlangeLength1 As Double, [BendSide As HemFeatureConstants], [BRType As HemFeatureConstants], [MiterType As HemFeatureConstants], [BendRadius2 As Double], [FlangeLength2 As Double], [SweepAngle As Double], [MiterAngle As Double], [BRWidth As Double], [BRLength As Double], [NeutralFactor As Double], [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [Hem*](Hem.md) | Creates the feature, optionally, using the specified Bend Deduction or Bend Allowance |
