<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / LoftedFlanges

## LoftedFlanges

*dispinterface* · `{029B1232-C658-11D2-88D5-080036937503}`

A collection of LoftedFlange objects.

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
| `Item(index As Variant)` | [LoftedFlange*](LoftedFlange.md) | The items in a collection. |
| `Add(NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, OriginRefs As Variant, ThicknessSide As FeaturePropertyConstants, varRadius As Variant, varNeutralFactor As Variant, varBnParamType As Variant, varBRType As Variant, varBRWidth As Variant, varBRLength As Variant, varCRType As Variant)` | [LoftedFlange*](LoftedFlange.md) | Adds an occurrence of the referenced object. |
| `AddEx(NumSections As Long, CrossSections As Variant, CrossSectionTypes As SAFEARRAY(FeaturePropertyConstants)*, Origins As Variant, OriginRefs As SAFEARRAY(FeaturePropertyConstants)*, ThicknessSide As FeaturePropertyConstants, dRadius As Double, dNeutralFactor As Double, BnParamType As FeaturePropertyConstants, BRType As FeaturePropertyConstants, dBRWidth As Double, dBRLength As Double, CRType As FeaturePropertyConstants, nNumVertexMaps As Long, MappedVertices1 As Variant, MappedVertices2 As Variant, BendDivideMethod As LoftedFlangeFeatureDivideBendConstants, DivideBendCount As Long, MaximumChordHieghtTolerance As Double, MaximumSegmentLength As Double, MaximunSegmentAngle As Double, IndexMarkLength As Double, AutoReliefType As LoftedFlangeFeatureAutoReliefConstants, AutoReliefTrimType As LoftedFlangeFeatureAutoReliefTrimConstants, BendingMethod As LoftedFlangeFeatureBendingMethodConstants)` | [LoftedFlange*](LoftedFlange.md) | Adds an occurrence of the referenced object. |
| `AddByBendDeductionOrBendAllowance(NumSections As Long, CrossSections As Variant, CrossSectionTypes As SAFEARRAY(FeaturePropertyConstants)*, Origins As Variant, OriginRefs As SAFEARRAY(FeaturePropertyConstants)*, ThicknessSide As FeaturePropertyConstants, dRadius As Double, dNeutralFactor As Double, BnParamType As FeaturePropertyConstants, BRType As FeaturePropertyConstants, dBRWidth As Double, dBRLength As Double, CRType As FeaturePropertyConstants, nNumVertexMaps As Long, MappedVertices1 As Variant, MappedVertices2 As Variant, BendDivideMethod As LoftedFlangeFeatureDivideBendConstants, DivideBendCount As Long, MaximumChordHieghtTolerance As Double, MaximumSegmentLength As Double, MaximunSegmentAngle As Double, IndexMarkLength As Double, AutoReliefType As LoftedFlangeFeatureAutoReliefConstants, AutoReliefTrimType As LoftedFlangeFeatureAutoReliefTrimConstants, BendingMethod As LoftedFlangeFeatureBendingMethodConstants, [BendCalculationMethod As Variant], [BendCalculationMethodValue As Variant])` | [LoftedFlange*](LoftedFlange.md) | Creates Lofted Flanges using Bend Deduction or Bend Allowance optionally |
