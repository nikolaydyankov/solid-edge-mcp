<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / HelixCutouts

## HelixCutouts

*dispinterface* · `{4763B97E-E976-11D0-A2D5-080036CAAC02}`

A collection of HelixCutout objects.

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
| `Item(index As Variant)` | [HelixCutout*](HelixCutout.md) | The items in a collection. |
| `AddFinite(HelixAxis As RefAxis*, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixCutout*](HelixCutout.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteSync(HelixAxis As Object, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixCutout*](HelixCutout.md) | Adds a 3-D feature object to an object collection. |
| `AddFromTo(HelixAxis As RefAxis*, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, FromPlane As Object, ToPlane As Object, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixCutout*](HelixCutout.md) | Adds or removes material from a feature between specified surfaces or reference planes. |
| `AddFromToSync(HelixAxis As Object, AxisStart As FeaturePropertyConstants, NumCrossSections As Long, CrossSectionArray As SAFEARRAY(Object)*, ProfileSide As FeaturePropertyConstants, Height As Double, Pitch As Double, NumberOfTurns As Double, HelixDir As FeaturePropertyConstants, FromPlane As Object, ToPlane As Object, [TaperAngle As Variant], [TaperSide As Variant], [EndPitch As Variant], [PitchRatio As Variant], [TaperStartRadius As Variant], [TaperEndRadius As Variant])` | [HelixCutout*](HelixCutout.md) | Adds or removes material from a feature between specified surfaces or reference planes. |
