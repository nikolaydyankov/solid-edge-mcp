<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / HelixProtrusions

## HelixProtrusions

*dispinterface* · `{B82ED1A4-E8A9-11D0-A2D4-080036CAAC02}`

A collection of HelixProtrusion objects.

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
| `Item(index As Variant)` | [HelixProtrusion*](HelixProtrusion.md) | The items in a collection. |
| `AddFinite(HelixAxis As RefAxis*, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixProtrusion*](HelixProtrusion.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteWithThinWall(HelixAxis As RefAxis*, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, ThinWall As Boolean, AddEndCaps As Boolean, RemoveInsideMaterial As Boolean, Thickness As Double, ThicknessSide As FeaturePropertyConstants, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixProtrusion*](HelixProtrusion.md) |  |
| `AddFiniteSync(HelixAxis As Object, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixProtrusion*](HelixProtrusion.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteSyncWithThinWall(HelixAxis As Object, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, ThinWall As Boolean, AddEndCaps As Boolean, RemoveInsideMaterial As Boolean, Thickness As Double, ThicknessSide As FeaturePropertyConstants, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixProtrusion*](HelixProtrusion.md) |  |
| `AddFromTo(HelixAxis As RefAxis*, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, FromPlane As Object, ToPlane As Object, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixProtrusion*](HelixProtrusion.md) | Adds or removes material from a feature between specified surfaces or reference planes. |
| `AddFromToWithThinWall(HelixAxis As RefAxis*, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, FromPlane As Object, ToPlane As Object, ThinWall As Boolean, AddEndCaps As Boolean, RemoveInsideMaterial As Boolean, Thickness As Double, ThicknessSide As FeaturePropertyConstants, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixProtrusion*](HelixProtrusion.md) |  |
| `AddFromToSync(HelixAxis As Object, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, FromPlane As Object, ToPlane As Object, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixProtrusion*](HelixProtrusion.md) | Adds or removes material from a feature between specified surfaces or reference planes. |
| `AddFromToSyncWithThinWall(HelixAxis As Object, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, FromPlane As Object, ToPlane As Object, ThinWall As Boolean, AddEndCaps As Boolean, RemoveInsideMaterial As Boolean, Thickness As Double, ThicknessSide As FeaturePropertyConstants, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixProtrusion*](HelixProtrusion.md) |  |
