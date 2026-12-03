<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyDrivenPartFeaturesTabAndSlot

## AssemblyDrivenPartFeaturesTabAndSlot

*dispinterface* · `{42CCACFE-37F7-4117-B569-89785E43F2AB}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Name` | `String` | read/write |  |
| `Suppress` | `Boolean` | read/write |  |
| `NumberOfTabs` | `Int` | read/write |  |
| `TabLength` | `Double` | read/write |  |
| `TabSpacing` | `Double` | read/write |  |
| `StartOffset` | `Double` | read/write |  |
| `EndOffset` | `Double` | read/write |  |
| `PatternType` | [TabAndSlotPatternOffsetTypeConstants](../SolidEdgePart/enums.md#tabandslotpatternoffsettypeconstants) | read/write |  |
| `SlotGapType` | [TabAndSlotGapTypeConstants](../SolidEdgePart/enums.md#tabandslotgaptypeconstants) | read/write |  |
| `SlotLegthGap` | `Double` | read/write |  |
| `SlotWidthGap` | `Double` | read/write |  |
| `SlotDepthGap` | `Double` | read/write |  |
| `TabTreatmentType` | [TabAndSlotTreatmentTypeConstants](../SolidEdgePart/enums.md#tabandslottreatmenttypeconstants) | read/write |  |
| `TabTreatmentSize` | `Double` | read/write |  |
| `SlotTreatmentType` | [TabAndSlotTreatmentTypeConstants](../SolidEdgePart/enums.md#tabandslottreatmenttypeconstants) | read/write |  |
| `SlotTreatmentSize` | `Double` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
| `RollToFeature()` | `void` |  |
| `GetTabEdgesAndSlotFaces([out] NumTabEdges As Int*, [out] TabEdgesArray As SAFEARRAY(Object)*, [out] TabStartVertex As Object*, [out] NumSlotFaces As Int*, [out] SlotFacesArray As SAFEARRAY(Object)*)` | `void` |  |
| `SetTabEdgesAndSlotFaces(NumTabEdges As Int, TabEdgesArray As SAFEARRAY(Object)*, TabStartVertex As Object, NumSlotFaces As Int, SlotFacesArray As SAFEARRAY(Object)*)` | `void` |  |
| `GetExtentData([out] ExtentType As TabAndSlotExtentTypeConstants*, [out] FiniteDistance As Double*, [out] KeyPointFlags As KeyPointExtentConstants*, [out] KeyPointOrTangentFace As Object*, [out] ToFaceOrPlane As Object*, [out] ToOffsetSide As OffsetSideConstants*, [out] ToOffsetDistance As Double*)` | `void` |  |
| `SetExtentData(ExtentType As TabAndSlotExtentTypeConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double)` | `void` |  |
