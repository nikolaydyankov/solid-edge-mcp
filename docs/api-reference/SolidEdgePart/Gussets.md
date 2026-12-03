<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Gussets

## Gussets

*dispinterface* · `{4D76A05A-BF59-4480-80EB-183C00ABC579}`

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
| `Item(index As Variant)` | [Gusset*](Gusset.md) |  |
| `AddByProfile(pGussetProfile As Profile*, fpcMaterialSide As FeaturePropertyConstants, fpcThicknessSide As FeaturePropertyConstants, dGussetWidth As Double, dTaperAngle As Double, gcGussetShape As GussetConstants, dFormedRadius As Double, gcRounding As GussetConstants, dPunchRadius As Double, dDieRadius As Double)` | [Gusset*](Gusset.md) |  |
| `AddByBend(pBendFace As Object, pBendEdge As Object, dDistanceFromEdge As Double, dGussetDepth As Double, dGussetWidth As Double, dTaperAngle As Double, gcGussetShape As GussetConstants, dFormedRadius As Double, gcRounding As GussetConstants, dPunchRadius As Double, dDieRadius As Double, gcPatternType As GussetConstants, nNumOccurrences As Long, dOccurrenceSpacing As Double)` | [Gusset*](Gusset.md) |  |
