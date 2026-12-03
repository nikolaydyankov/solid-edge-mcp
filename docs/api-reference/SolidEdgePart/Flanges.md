<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Flanges

## Flanges

*dispinterface* · `{13A68F01-6E49-11D0-B8C7-0800366A5402}`

A collection of Flange objects.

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
| `Item(index As Variant)` | [Flange*](Flange.md) | The items in a collection. |
| `Add(pLocatedEdge As Object, FlangeSide As FeaturePropertyConstants, FlangeLength As Double, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRLength As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [OffsetType As Variant], [OffsetValue As Variant])` | [Flange*](Flange.md) | Adds an occurrence of the referenced object. |
| `AddByMatchFace(pLocatedEdge As Object, FlangeSide As FeaturePropertyConstants, FlangeLength As Double, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRLength As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [MatchFace As Variant], [MatchFaceOffsetType As Variant], [MatchFaceOffsetValue As Variant])` | [Flange*](Flange.md) |  |
| `AddSync(pLocatedEdge As Object, FlangeLength As Double, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRLength As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [PartialFlangeStartPoint As Variant])` | [Flange*](Flange.md) | Adds an occurrence of the referenced object. |
| `AddFlangeByFace(pLocatedEdge As Object, pRefFace As Object, FlangeSide As FeaturePropertyConstants, FlangeLength As Double, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRLength As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [OffsetType As Variant], [OffsetValue As Variant])` | [Flange*](Flange.md) |  |
| `AddByBendDeductionOrBendAllowance(pLocatedEdge As Object, FlangeSide As FeaturePropertyConstants, FlangeLength As Double, vtKeyPointOrTangentFace As Variant, vtKeyPointFlags As Variant, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRLength As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [OffsetType As Variant], [OffsetValue As Variant], [ExtendedBendRelief As Variant], [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [Flange*](Flange.md) | Creates Flanges using Bend Deduction or Bend Allowance optionally |
| `AddByMatchFaceAndBendDeductionOrBendAllowance(pLocatedEdge As Object, FlangeSide As FeaturePropertyConstants, FlangeLength As Double, vtKeyPointOrTangentFace As Variant, vtKeyPointFlags As Variant, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRLength As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [MatchFace As Variant], [MatchFaceOffsetType As Variant], [MatchFaceOffsetValue As Variant], [ExtendedBendRelief As Variant], [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [Flange*](Flange.md) | Creates Flanges using Matched Face and, optionally, using Bend Deduction or Bend Allowance |
| `AddFlangeByFaceAndBendDeductionOrBendAllowance(pLocatedEdge As Object, pRefFace As Object, FlangeSide As FeaturePropertyConstants, FlangeLength As Double, vtKeyPointOrTangentFace As Variant, vtKeyPointFlags As Variant, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRLength As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [OffsetType As Variant], [OffsetValue As Variant], [ExtendedBendRelief As Variant], [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [Flange*](Flange.md) | Creates Flanges using a Face and, optionally, using Bend Deduction or Bend Allowance |
| `AddSyncByBendDeductionOrBendAllowance(pLocatedEdge As Object, FlangeLength As Double, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRLength As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [PartialFlangeStartPoint As Variant], [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [Flange*](Flange.md) | Creates Sync Flanges using Bend Deduction or Bend Allowance optionally |
