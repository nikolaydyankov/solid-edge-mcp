<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MultiEdgeFlanges

## MultiEdgeFlanges

*dispinterface* · `{6B1C1D4F-FE42-4557-A1F2-BDF30D107F87}`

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
| `Item(index As Variant)` | [MultiEdgeFlange*](MultiEdgeFlange.md) | The items in a collection. |
| `Add(NumberOfEdges As Long, Edges As SAFEARRAY(Object)*, FlangeSide As FeaturePropertyConstants, dFlangeLength As Double, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRDepth As Variant], [ExtendeliefType As Variant], [bIncludeReliefInWidth As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [dWidthOrOffset1 As Variant], [dWidthOrOffset2 As Variant], [bApplyMiter As Variant], [OffsetType As Variant], [OffsetValue As Variant], [bApplyAutoTrim As Variant], [TrimGapValue As Variant], [pKeyPointObj As Variant], [KeyPointFlags As Variant])` | [MultiEdgeFlange*](MultiEdgeFlange.md) | Adds an occurrence of the referenced object. |
| `AddByBendDeductionOrBendAllowance(NumberOfEdges As Long, sedges As SAFEARRAY(Object)*, FlangeSide As FeaturePropertyConstants, dFlangeLength As Double, [ThicknessSide As Variant], [InsideRadius As Variant], [DimSide As Variant], [BRType As Variant], [BRWidth As Variant], [BRDepth As Variant], [ExtendeliefType As Variant], [bIncludeReliefInWidth As Variant], [CRType As Variant], [NeutralFactor As Variant], [BnParamType As Variant], [BendAngle As Variant], [FlangeType As Variant], [dWidthOrOffset1 As Variant], [dWidthOrOffset2 As Variant], [bApplyMiter As Variant], [OffsetType As Variant], [OffsetValue As Variant], [bApplyAutoTrim As Variant], [TrimGapValue As Variant], [pKeyPointObj As Variant], [KeyPointFlags As Variant], [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [MultiEdgeFlange*](MultiEdgeFlange.md) | Adds an occurrence of the referenced object. |
