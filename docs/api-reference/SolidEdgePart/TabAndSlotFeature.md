<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / TabAndSlotFeature

## TabAndSlotFeature

*dispinterface* · `{70F0D05D-59C3-4020-BE43-7E61B8A38E05}`

An occurrence of a TabAndSlot feature in a Sheet Metal part.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `NumberOfTabs` | `Int` | read/write | Number of Tab occurrences |
| `TabLength` | `Double` | read/write | Length of a Tab occurrence |
| `TabSpacing` | `Double` | read/write | Spacing between Tab occurrences |
| `StartOffset` | `Double` | read/write | Start Ofset for the first Tab occurrence |
| `EndOffset` | `Double` | read/write | End Ofset for the last Tab occurrence |
| `PatternType` | [TabAndSlotPatternOffsetTypeConstants](enums.md#tabandslotpatternoffsettypeconstants) | read/write | Type of Patter(Fit/Fill) |
| `SlotGapType` | [TabAndSlotGapTypeConstants](enums.md#tabandslotgaptypeconstants) | read/write | Slot gap Type(Single/Multiple) |
| `SlotLegthGap` | `Double` | read/write | Slot Length Gap |
| `SlotWidthGap` | `Double` | read/write | Slot Width Gap |
| `SlotDepthGap` | `Double` | read/write | Slot Depth Gap |
| `TabTreatmentType` | [TabAndSlotTreatmentTypeConstants](enums.md#tabandslottreatmenttypeconstants) | read/write | Tab Treatment Type |
| `TabTreatmentSize` | `Double` | read/write | Tab Treatment Size |
| `SlotTreatmentType` | [TabAndSlotTreatmentTypeConstants](enums.md#tabandslottreatmenttypeconstants) | read/write | Slot Treatment Type |
| `SlotTreatmentSize` | `Double` | read/write | Slot Treatment Size |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetTabEdgesAndSlotFaces([out] NumTabEdges As Int*, [out] TabEdgesArray As SAFEARRAY(Object)*, [out] TabStartVertex As Object*, [out] NumSlotFaces As Int*, [out] SlotFacesArray As SAFEARRAY(Object)*)` | `void` | Get Connected Tab Edges and Slot Faces |
| `SetTabEdgesAndSlotFaces(NumTabEdges As Int, TabEdgesArray As SAFEARRAY(Object)*, TabStartVertex As Object, NumSlotFaces As Int, SlotFacesArray As SAFEARRAY(Object)*)` | `void` | Set Connected Tab Edges and Slot Faces |
| `GetExtentData([out] ExtentType As TabAndSlotExtentTypeConstants*, [out] FiniteDistance As Double*, [out] KeyPointFlags As KeyPointExtentConstants*, [out] KeyPointOrTangentFace As Object*, [out] ToFaceOrPlane As Object*, [out] ToOffsetSide As OffsetSideConstants*, [out] ToOffsetDistance As Double*)` | `void` | Get Extent Data |
| `SetExtentData(ExtentType As TabAndSlotExtentTypeConstants, FiniteDistance As Double, KeyPointFlags As KeyPointExtentConstants, KeyPointOrTangentFace As Object, ToFaceOrPlane As Object, ToOffsetSide As OffsetSideConstants, ToOffsetDistance As Double)` | `void` | Set Extent Data |
