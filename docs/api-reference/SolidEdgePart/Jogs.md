<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Jogs

## Jogs

*dispinterface* · `{F4FAE5A1-B434-11D2-A002-080036807603}`

A collection of Jog objects.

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
| `Item(index As Variant)` | [Jog*](Jog.md) | The items in a collection. |
| `AddFinite(Profile As Profile*, Extent As Double, MaterialSide As JogFeatureConstants, MovingSide As JogFeatureConstants, JogDirection As JogFeatureConstants, [BendRadius As Variant], [DimensionType As Variant], [NeutralFactor As Variant], [BendParameterType As Variant], [BendReliefType As Variant], [BendReliefWidth As Variant], [BendReliefDepth As Variant], [CornerReliefType As Variant], [ExtendMoldLines As Variant])` | [Jog*](Jog.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteByKeyPoint(Profile As Profile*, KeyPointOrTangentFace As Object, KeyPointFlag As KeyPointExtentConstants, MaterialSide As JogFeatureConstants, MovingSide As JogFeatureConstants, JogDirection As JogFeatureConstants, [BendRadius As Variant], [DimensionType As Variant], [NeutralFactor As Variant], [BendParameterType As Variant], [BendReliefType As Variant], [BendReliefWidth As Variant], [BendReliefDepth As Variant], [CornerReliefType As Variant], [ExtendMoldLines As Variant])` | [Jog*](Jog.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
| `AddFiniteByBendDeductionOrBendAllowance(Profile As Profile*, Extent As Double, MaterialSide As JogFeatureConstants, MovingSide As JogFeatureConstants, JogDirection As JogFeatureConstants, [BendRadius As Variant], [DimensionType As Variant], [NeutralFactor As Variant], [BendParameterType As Variant], [BendReliefType As Variant], [BendReliefWidth As Variant], [BendReliefDepth As Variant], [CornerReliefType As Variant], [ExtendMoldLines As Variant], [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [Jog*](Jog.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteByKeyPointAndBendDeductionOrBendAllowance(Profile As Profile*, KeyPointOrTangentFace As Object, KeyPointFlag As KeyPointExtentConstants, MaterialSide As JogFeatureConstants, MovingSide As JogFeatureConstants, JogDirection As JogFeatureConstants, [BendRadius As Variant], [DimensionType As Variant], [NeutralFactor As Variant], [BendParameterType As Variant], [BendReliefType As Variant], [BendReliefWidth As Variant], [BendReliefDepth As Variant], [CornerReliefType As Variant], [ExtendMoldLines As Variant], [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [Jog*](Jog.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
