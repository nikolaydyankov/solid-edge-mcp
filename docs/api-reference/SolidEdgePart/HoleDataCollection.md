<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / HoleDataCollection

## HoleDataCollection

*dispinterface* · `{0FD1A8F0-E221-11CE-81B1-0800363A1E02}`

Represents a collection of HoleData objects.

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
| `Item(index As Variant)` | [HoleData*](HoleData.md) | The items in a collection. |
| `Add(HoleType As FeaturePropertyConstants, HoleDiameter As Double, [CounterboreDiameter As Variant], [CounterboreDepth As Variant], [CountersinkDiameter As Variant], [CountersinkAngle As Variant], [BottomAngle As Variant], [TreatmentType As Variant], [TaperMethod As Variant], [Taper As Variant], [ThreadMinorDiameter As Variant], [ThreadDepthMethod As Variant], [ThreadDepth As Variant], [VBottomDimType As Variant], [TaperDimType As Variant], [CounterboreProfileLocationType As Variant], [TaperLValue As Variant], [TaperRValue As Variant], [ThreadExternalDiameter As Variant], [ThreadDescription As Variant], [IgnoreSavedDefaultValues As Variant])` | [HoleData*](HoleData.md) | Adds an occurrence of the referenced object. |
| `Copy(pSrcHoleData As HoleData*)` | [HoleData*](HoleData.md) |  |
| `AddEx(HoleType As FeaturePropertyConstants, [Standard As Variant], [SubType As Variant], [Size As Variant], [Fit As Variant], [HoleDiameter As Variant], [CounterboreDiameter As Variant], [CounterboreDepth As Variant], [CountersinkDiameter As Variant], [CountersinkAngle As Variant], [BottomAngle As Variant], [TreatmentType As Variant], [TaperMethod As Variant], [Taper As Variant], [ThreadMinorDiameter As Variant], [ThreadDepthMethod As Variant], [ThreadDepth As Variant], [VBottomDimType As Variant], [TaperDimType As Variant], [CounterboreProfileLocationType As Variant], [TaperLValue As Variant], [TaperRValue As Variant], [ThreadExternalDiameter As Variant], [ThreadDescription As Variant], [IgnoreSavedDefaultValues As Variant], [ThreadDiameterOption As Variant], [ThreadTapDrillDiameter As Variant], [HeadClearance As Variant], [StartChamferOn As Variant], [StartChamferSetback As Variant], [StartChamferAngle As Variant], [NeckChamferOn As Variant], [NeckChamferSetback As Variant], [NeckChamferAngle As Variant], [EndChamferOn As Variant], [EndChamferSetback As Variant], [EndChamferAngle As Variant])` | [HoleData*](HoleData.md) | Adds an occurrence of the referenced object. |
