<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SlotGroup

## SlotGroup

*dispinterface* · `{E1402C29-93DA-4F93-8BF2-B35F57F1EC61}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `SlotType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `SlotEndCondition` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `SlotWidth` | `Double` | read/write |  |
| `SlotOffsetWidth` | `Double` | read/write |  |
| `SlotOffsetDepth` | `Double` | read/write |  |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddSyncOccurrence(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, SlotType As FeaturePropertyConstants, SlotEndCondition As FeaturePropertyConstants, SlotWidth As Double, SlotOffsetWidth As Double, SlotOffsetDepth As Double, ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, FromFaceOrPlane As Object, FromOffsetSide As OffsetSideConstants, FromOffsetDistance As Double, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double)` | `void` |  |
| `Item(index As Variant)` | `IUnknown` | The items in a collection. |
| `AddSyncOccurrenceMultiBody(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, SlotType As FeaturePropertyConstants, SlotEndCondition As FeaturePropertyConstants, SlotWidth As Double, SlotOffsetWidth As Double, SlotOffsetDepth As Double, ExtentType As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, FromFaceOrPlane As Object, FromOffsetSide As OffsetSideConstants, FromOffsetDistance As Double, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double, NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | `void` |  |
| `GetBodyArray([out] MultiBodyCut As Boolean*, [out] NumberOfBodies As Long*, [out] BodyArray As SAFEARRAY(Object)*)` | `void` | Returns Body array of the referenced multi-body feature |
| `SetBodyArray(MultiBodyCut As Boolean, NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | `void` | Sets Body array of the referenced multi-body feature |
| `ResetMultiBodyCut()` | `void` |  |
