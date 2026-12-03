<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MountingBossCollection

## MountingBossCollection

*dispinterface* · `{9FB107D4-ED11-4E59-99D8-BB289F36F031}`

A collection of MountingBoss objects.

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
| `Item(index As Variant)` | [MountingBoss*](MountingBoss.md) | The items in a collection. |
| `Add(NumberOfProfiles As Long, ProfilesArray As Variant, ProfilePlaneSide As FeaturePropertyConstants, BossDiameter As Double, [MountingHoleEnabled As Variant], [MountingHoleDiameter As Variant], [MountingHoleDepth As Variant], [RibsEnabled As Variant], [NumberOfRibs As Variant], [RibThickness As Variant], [RibOffset As Variant], [RibExtent As Variant], [RibGrade As Variant], [RibTaper As Variant], [DraftEnabled As Variant], [DraftAngle As Variant], [RoundEnabled As Variant], [RoundRadius As Variant])` | [MountingBoss*](MountingBoss.md) | Adds an occurrence of the referenced object. |
