<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FaceOffsets

## FaceOffsets

*dispinterface* · `{9358FE2C-16FF-4234-800C-DC899A8EB306}`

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
| `Item(index As Variant)` | [FaceOffset*](FaceOffset.md) |  |
| `Add(FacesToOffset As Object, BlendRecreation As FeaturePropertyConstants, AlongOrReverseVector As FeaturePropertyConstants, offsetDistance As Double, ToReferenceEntity As Object, ToKeyPoint As Object, DistanceFromKeyPoint As Double, AlongOrReverseDirectionToKeyPoint As FeaturePropertyConstants)` | [FaceOffset*](FaceOffset.md) |  |
| `AddEx(NumFaces As Long, FacesToBeOffset As SAFEARRAY(Object)*, FaceOffsetType As FaceOffsetConstants, NumOfLiveRules As Long, LiveRules As SAFEARRAY(LiveRulesConstants)*, LiveRulesOnOff As SAFEARRAY(Boolean)*, BlendRecreation As FeaturePropertyConstants, AlongOrReverseVector As FeaturePropertyConstants, offsetDistance As Double, ToReferenceEntity As Object, ToKeyPoint As Object, DistanceFromKeyPoint As Double, AlongOrReverseDirectionToKeyPoint As FeaturePropertyConstants)` | [FaceOffset*](FaceOffset.md) |  |
