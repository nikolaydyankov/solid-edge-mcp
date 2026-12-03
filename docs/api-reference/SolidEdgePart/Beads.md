<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Beads

## Beads

*dispinterface* · `{EA3650A1-DC36-11D2-BDA5-08003641AB02}`

Represents a collection of Bead objects.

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
| `Item(index As Variant)` | [Bead*](Bead.md) | The items in a collection. |
| `Add(nNumPathProfiles As Long, ProfileArray As SAFEARRAY(Object)*, BeadType As FeaturePropertyConstants, BeadHeight As Double, BeadWidth As Double, BeadTaperAngle As Double, BeadFormRadius As Double, BeadPunchRadius As Double, BeadDieRadius As Double, BeadRoundOption As FeaturePropertyConstants, BeadSide As FeaturePropertyConstants, EndConditionType As FeaturePropertyConstants, EndPunchWidth As Double)` | [Bead*](Bead.md) | Add-a-bead |
