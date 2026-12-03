<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Slots

## Slots

*dispinterface* · `{C5F08063-C2F9-432F-A592-B16619C41C0F}`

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
| `Item(index As Variant)` | [Slot*](Slot.md) | The items in a collection. |
| `Add(Profile As Profile*, SlotType As FeaturePropertyConstants, SlotEndCondition As FeaturePropertyConstants, SlotWidth As Double, SlotOffsetWidth As Double, SlotOffsetDepth As Double, ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, ExtentType2 As FeaturePropertyConstants, ExtentSide2 As FeaturePropertyConstants, FiniteDistance2 As Double, KeyPointFlags2 As KeyPointExtentConstants, KeyPointOrTangentFace2 As Object, FromFaceOrPlane As Object, FromOffsetSide As OffsetSideConstants, FromOffsetDistance As Double, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double)` | [Slot*](Slot.md) |  |
| `AddEx(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, SlotType As FeaturePropertyConstants, SlotEndCondition As FeaturePropertyConstants, SlotWidth As Double, SlotOffsetWidth As Double, SlotOffsetDepth As Double, ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, FromFaceOrPlane As Object, FromOffsetSide As OffsetSideConstants, FromOffsetDistance As Double, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double)` | [Slot*](Slot.md) |  |
| `AddSync(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, SlotType As FeaturePropertyConstants, SlotEndCondition As FeaturePropertyConstants, SlotWidth As Double, SlotOffsetWidth As Double, SlotOffsetDepth As Double, ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, FromFaceOrPlane As Object, FromOffsetSide As OffsetSideConstants, FromOffsetDistance As Double, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double)` | [SlotGroup*](SlotGroup.md) |  |
| `AddMultiBody(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, SlotType As FeaturePropertyConstants, SlotEndCondition As FeaturePropertyConstants, SlotWidth As Double, SlotOffsetWidth As Double, SlotOffsetDepth As Double, ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, FromFaceOrPlane As Object, FromOffsetSide As OffsetSideConstants, FromOffsetDistance As Double, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double, NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | [Slot*](Slot.md) |  |
| `AddSyncMultiBody(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, SlotType As FeaturePropertyConstants, SlotEndCondition As FeaturePropertyConstants, SlotWidth As Double, SlotOffsetWidth As Double, SlotOffsetDepth As Double, ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, FromFaceOrPlane As Object, FromOffsetSide As OffsetSideConstants, FromOffsetDistance As Double, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double, NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | [SlotGroup*](SlotGroup.md) |  |
