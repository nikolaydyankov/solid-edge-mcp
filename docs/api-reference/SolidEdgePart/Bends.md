<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Bends

## Bends

*dispinterface* · `{F56260F7-A46C-11D2-99C1-080036947803}`

A collection of Bend objects.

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
| `Item(index As Variant)` | [Bend*](Bend.md) | The items in a collection. |
| `Add(Profile As Object, BendAngle As Double, BendPZLSide As BendFeatureConstants, MovingSide As BendFeatureConstants, BendDirection As BendFeatureConstants, [BendRadius As Variant], [NeutralFactor As Variant], [BendParamType As Variant], [BendReliefType As Variant], [BendReliefWidth As Variant], [BendReliefDepth As Variant], [CornerReliefType As Variant], [ExtendMoldLines As Variant], [BendState As Variant])` | [Bend*](Bend.md) | Adds an occurrence of the referenced object. |
| `AddByBendDeductionOrBendAllowance(Profile As Object, BendAngle As Double, BendPZLSide As BendFeatureConstants, MovingSide As BendFeatureConstants, BendDirection As BendFeatureConstants, [BendRadius As Variant], [NeutralFactor As Variant], [BendParamType As Variant], [BendReliefType As Variant], [BendReliefWidth As Variant], [BendReliefDepth As Variant], [CornerReliefType As Variant], [ExtendMoldLines As Variant], [BendState As Variant], [vtBendCalculationMethod As Variant], [vtBendCalculationMethodValue As Variant])` | [Bend*](Bend.md) | Adds an occurrence of the referenced object. |
