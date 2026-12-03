<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Vents

## Vents

*dispinterface* · `{359F4E78-A7F6-4D75-8E86-3B8F3BE21F35}`

A collection of Vent objects.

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
| `Item(index As Variant)` | [Vent*](Vent.md) | The items in a collection. |
| `AddFinite(NumberOfBoundaryCurves As Long, BoundaryCurves As SAFEARRAY(Object)*, ExtentSide As VentExtentSideConstants, ExtentDepth As Double, [NumberOfRibCurves As Variant], [RibCurves As Variant], [RibThickness As Variant], [RibOffset As Variant], [RibDepth As Variant], [RibExtension As Variant], [NumberOfSparCurves As Variant], [SparCurves As Variant], [SparThickness As Variant], [SparOffset As Variant], [SparDepth As Variant], [SparExtension As Variant], [DraftEnabled As Variant], [DraftAngle As Variant], [DraftFromOutsideEdges As Variant], [DraftSide As Variant], [RoundEnabled As Variant], [RoundRadius As Variant])` | [Vent*](Vent.md) | Adds a 3-D feature object to an object collection. |
| `AddThroughNext(NumberOfBoundaryCurves As Long, BoundaryCurves As SAFEARRAY(Object)*, ExtentSide As VentExtentSideConstants, [NumberOfRibCurves As Variant], [RibCurves As Variant], [RibThickness As Variant], [RibOffset As Variant], [RibDepth As Variant], [RibExtension As Variant], [NumberOfSparCurves As Variant], [SparCurves As Variant], [SparThickness As Variant], [SparOffset As Variant], [SparDepth As Variant], [SparExtension As Variant], [DraftEnabled As Variant], [DraftAngle As Variant], [DraftFromOutsideEdges As Variant], [DraftSide As Variant], [RoundEnabled As Variant], [RoundRadius As Variant])` | [Vent*](Vent.md) | Adds or removes material from a feature starting at a specified surface and extending through the next closed intersection in the feature. |
| `AddThroughAll(NumberOfBoundaryCurves As Long, BoundaryCurves As SAFEARRAY(Object)*, ExtentSide As VentExtentSideConstants, [NumberOfRibCurves As Variant], [RibCurves As Variant], [RibThickness As Variant], [RibOffset As Variant], [RibDepth As Variant], [RibExtension As Variant], [NumberOfSparCurves As Variant], [SparCurves As Variant], [SparThickness As Variant], [SparOffset As Variant], [SparDepth As Variant], [SparExtension As Variant], [DraftEnabled As Variant], [DraftAngle As Variant], [DraftFromOutsideEdges As Variant], [DraftSide As Variant], [RoundEnabled As Variant], [RoundRadius As Variant])` | [Vent*](Vent.md) | Adds or removes material from a feature starting at a specified surface and extending through all surfaces in the feature. |
| `AddFiniteByKeyPoint(NumberOfBoundaryCurves As Long, BoundaryCurves As SAFEARRAY(Object)*, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants, [NumberOfRibCurves As Variant], [RibCurves As Variant], [RibThickness As Variant], [RibOffset As Variant], [RibDepth As Variant], [RibExtension As Variant], [NumberOfSparCurves As Variant], [SparCurves As Variant], [SparThickness As Variant], [SparOffset As Variant], [SparDepth As Variant], [SparExtension As Variant], [DraftEnabled As Variant], [DraftAngle As Variant], [DraftFromOutsideEdges As Variant], [DraftSide As Variant], [RoundEnabled As Variant], [RoundRadius As Variant])` | [Vent*](Vent.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
