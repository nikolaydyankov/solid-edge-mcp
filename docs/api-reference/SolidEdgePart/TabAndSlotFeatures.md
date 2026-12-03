<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / TabAndSlotFeatures

## TabAndSlotFeatures

*dispinterface* · `{443E6C71-EE96-40E2-ACC4-EBFB64C4E643}`

A collection of TabAndSlot objects.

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
| `Item(index As Variant)` | [TabAndSlotFeature*](TabAndSlotFeature.md) | The items in a collection. |
| `Add(NumTabEdges As Int, TabEdgesArray As SAFEARRAY(Object)*, TabStartVertex As Object, NumSlotFaces As Int, SlotFacesArray As SAFEARRAY(Object)*, NumberOfTabs As Int, TabLength As Double, TabSpacing As Double, StartOffset As Double, EndOffset As Double, PatternType As TabAndSlotPatternOffsetTypeConstants, SlotGapType As TabAndSlotGapTypeConstants, SlotLegthGap As Double, SlotWidthGap As Double, SlotDepthGap As Double, ExtentType As TabAndSlotExtentTypeConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double, TabTreatmentType As TabAndSlotTreatmentTypeConstants, TabTreatmentSize As Double, SlotTreatmentType As TabAndSlotTreatmentTypeConstants, SlotTreatmentSize As Double)` | [TabAndSlotFeature*](TabAndSlotFeature.md) | Adds an occurrence of the referenced object. |
