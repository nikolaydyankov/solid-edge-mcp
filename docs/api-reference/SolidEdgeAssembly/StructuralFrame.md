<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / StructuralFrame

## StructuralFrame

*dispinterface* · `{4BAAA61F-14EF-4F61-8D70-26599F8D4328}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the active application object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `AutoPosition` | `Boolean` | read/write |  |
| `GlobalDocument` | `String` | read/write |  |
| `Visible` | `Boolean` | read/write |  |
| `SingleFrameForCollinearPaths` | `Boolean` | read/write |  |
| `SingleFrameForTangentialPaths` | `Boolean` | read/write |  |
| `WeldGap` | `Double` | read/write | Get and Set the Weld Gap value of frame |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetGlobalEndCondition([out] EndCondition As StructuralFrameEndConditionConstants*, [[out] dValue As Variant*])` | `void` |  |
| `SetGlobalEndCondition(EndCondition As StructuralFrameEndConditionConstants, [dValue As Variant])` | `void` |  |
| `SetFramePath(NumPathSegments As Long, [in,out] PathSegments As SAFEARRAY(Long)*)` | `void` |  |
| `GetFramePath([out] NumPathSegments As Long*, [in,out] PathSegments As SAFEARRAY(Long)*)` | `void` |  |
| `GetSections([out] NumSections As Long*, [in,out] Sections As SAFEARRAY(Long)*)` | `void` |  |
| `GetRedefineSectionPlacement(SectionId As Long, [[out] Rotation As Variant*], [[out] XDistance As Variant*], [[out] YDistance As Variant*])` | `void` |  |
| `SetRedefineSectionPlacement(SectionId As Long, [Rotation As Variant], [XDistance As Variant], [YDistance As Variant])` | `void` |  |
| `GetRedefineSectionDocument(SectionId As Long, [out] PartFileDocument As String*)` | `void` |  |
| `SetRedefineSectionDocument(SectionId As Long, PartFileDocument As String)` | `void` |  |
| `GetOverrideEndCondition(NumSegments As Long, SegmentIds As SAFEARRAY(Long), [out] EndCondition As StructuralFrameEndConditionConstants*, [[out] dValue As Variant*])` | `void` |  |
| `SetOverrideEndCondition(NumSegments As Long, SegmentIds As SAFEARRAY(Long), EndCondition As StructuralFrameEndConditionConstants, [dValue As Variant])` | `void` |  |
| `CutLength([out] dCutLength As Double*, [[out] bExactLength As Variant*])` | `void` |  |
| `SegmentCutLength(SectionId As Long, [out] dCutLength As Double*, [[out] bExactLength As Variant*])` | `void` |  |
| `GetFramePathObjects([out] NumPathSegments As Long*, [in,out] PathSegments As SAFEARRAY(Object)*)` | `void` |  |
| `ReturnPathForGivenSectionID(SectionId As Long, [[out] PathId As Variant*], [[out] PathAsObject As Variant*])` | `void` |  |
| `ReturnOccurrenceForGivenSectionID(SectionId As Long, [[out] OccurrenceID As Variant*], [[out] OccurrenceAsObject As Variant*])` | `void` |  |
| `GetPlaneOrientationForGivenSectionID(SectionId As Long, [[out] XOffset As Variant*], [[out] YOffset As Variant*], [[out] ZOffset As Variant*], [[out] XRotation As Variant*], [[out] YRotation As Variant*], [[out] ZRotation As Variant*])` | `void` |  |
| `GetSetionIDObject(SectionId As Long, [out] ProfileObject As Object*)` | `void` |  |
| `RetrieveHoleLocation()` | `void` | Retrieves the construction surfaces representing the hole locations from the cross section component file. These surfaces can be used to create holes as per the standard at appropriate locations in the frames. |
| `DeleteHoleLocation()` | `void` | Deletes the construction surfaces from the frame. |
| `AssociateLegacyFrameToCrossSection()` | `void` |  |
| `MiterCut(SectionId As Long, [out] MiterCut1 As Double*, [out] MiterCut2 As Double*)` | `void` |  |
| `FrameSaveAs(FileName As String)` | `void` |  |
| `FrameSaveAsTranslated(FileName As String)` | `void` |  |
| `FrameSaveAsBiDM(FilePath As String, DocumentNumber As String, Revision As String, Title As String)` | `String` |  |
| `SideFaceEndAngle(SectionId As Long, [out] SideFaceEndAngle1 As Double*, [out] SideFaceEndAngle2 As Double*)` | `void` | Get and sets the Side End Angle Value |
| `EndFaceEndAngle(SectionId As Long, [out] EndFaceEndAngle1 As Double*, [out] EndFaceEndAngle2 As Double*)` | `void` | Get and sets the End Face End Angle Value |
| `GetOverrideEndConditionEx(NumSegments As Long, SegmentIds As SAFEARRAY(Long), [out] EndCondition As StructuralFrameEndConditionConstants*, [[out] dValueEndConditionOrWeldGap As Variant*], [[out] bApplyWeldGap As Boolean*])` | `void` | Get Override End Conditions and Weld Gap |
| `SetOverrideEndConditionEx(NumSegments As Long, SegmentIds As SAFEARRAY(Long), EndCondition As StructuralFrameEndConditionConstants, [dValueEndConditionOrWeldGap As Variant], [bApplyWeldGap As Boolean])` | `void` | Set Override End Conditions and Weld Gap |
| `GetSplitPath()` | `Boolean` | Get Whether path split option was true for the frame created |
| `ApplyExtendTrimToTools(NumTargetSegments As Long, TargetSegmentIds As SAFEARRAY(Long), Position As StructuralFrameExtendTrimPositionConstants, NumTools As Long, Tools As SAFEARRAY(Object)*)` | `void` | Apply Extend/Trim operation to multiple faces, planes and bodies |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
