# Community code (SolidEdgeCommunity on GitHub)

Shallow copies (no git history) of the public repos at https://github.com/SolidEdgeCommunity, taken 2026-12-03. Each repo keeps its own LICENSE. These are working C#/VB/C++ programs against the same COM API — the best source of real-world usage patterns.

| Folder | Upstream | Contents |
|---|---|---|
| [Samples](Samples/) | SolidEdgeCommunity/Samples | ~150 small console programs grouped by environment (cs/vb, some cpp/vba) |
| [SDK](SDK/) | SolidEdgeCommunity/SDK | `src/SolidEdgeSDK.cs` helper include (OleMessageFilter, connect/start helpers) + add-in samples |
| [SolidEdge.Community](SolidEdge.Community/) | SolidEdgeCommunity/SolidEdge.Community | Extension methods over the API (typed helpers for documents, environments, variables, …) |
| [SolidEdge.Community.AddIn](SolidEdge.Community.AddIn/) | SolidEdgeCommunity/SolidEdge.Community.AddIn | Add-in framework (ribbons, edge bar, view overlays) |
| [Templates](Templates/) | SolidEdgeCommunity/Templates | Visual Studio project templates |
| [CodeProject](CodeProject/) | SolidEdgeCommunity/CodeProject | Source for CodeProject articles (add-ins, interop) |

## Sample index

### AddIn

- [DemoAddIn](Samples/AddIn/DemoAddIn/) — cpp cs vb 

### Assembly

- [AddDerivedConfiguration](Samples/Assembly/AddDerivedConfiguration/) — cpp cs vb 
- [AddNewConfigurationAndApply](Samples/Assembly/AddNewConfigurationAndApply/) — cs vb 
- [AddOccurrenceByFilename](Samples/Assembly/AddOccurrenceByFilename/) — cs vb 
- [AddOccurrenceWithMatrix](Samples/Assembly/AddOccurrenceWithMatrix/) — cs vb 
- [AddOccurrencesWithTransform](Samples/Assembly/AddOccurrencesWithTransform/) — cs vb 
- [CreateCoffeePot](Samples/Assembly/CreateCoffeePot/) — cs vb 
- [CreateDocument](Samples/Assembly/CreateDocument/) — cs vb 
- [CreateStructuralFrame](Samples/Assembly/CreateStructuralFrame/) — cs vb 
- [DeleteOccurrenceGroundRelations](Samples/Assembly/DeleteOccurrenceGroundRelations/) — cs vb 
- [ReportBom](Samples/Assembly/ReportBom/) — cs vb 
- [ReportConfigurations](Samples/Assembly/ReportConfigurations/) — cs vb 
- [ReportDocumentTree](Samples/Assembly/ReportDocumentTree/) — cs vb 
- [ReportInterference](Samples/Assembly/ReportInterference/) — cs vb 
- [ReportOccurrenceRelations](Samples/Assembly/ReportOccurrenceRelations/) — cs vb 
- [ReportOccurrences](Samples/Assembly/ReportOccurrences/) — cs vb 
- [ReportRangeBoxes](Samples/Assembly/ReportRangeBoxes/) — cs vb 
- [ReportRelations3d](Samples/Assembly/ReportRelations3d/) — cs vb 
- [ReportTubes](Samples/Assembly/ReportTubes/) — cpp cs vb 
- [ReportVariables](Samples/Assembly/ReportVariables/) — cpp cs vb 
- [SaveAsJT](Samples/Assembly/SaveAsJT/) — cs vb 
- [SelectUnderConstrainedOccurrences](Samples/Assembly/SelectUnderConstrainedOccurrences/) — cs vb 

### Draft

- [AddSheet](Samples/Draft/AddSheet/) — cpp cs vb 
- [BatchPrint](Samples/Draft/BatchPrint/) — cs vb 
- [ConvertDrawingViewsTo2D](Samples/Draft/ConvertDrawingViewsTo2D/) — cs vb 
- [ConvertPropertyText](Samples/Draft/ConvertPropertyText/) — cs vb vba 
- [CopyPartsListsToClipboard](Samples/Draft/CopyPartsListsToClipboard/) — cs vb 
- [CreateBalloon](Samples/Draft/CreateBalloon/) — cs vb 
- [CreateCircle2dByCenterRadius](Samples/Draft/CreateCircle2dByCenterRadius/) — cs vb 
- [CreateCirclesWithDimensions](Samples/Draft/CreateCirclesWithDimensions/) — cs vb 
- [CreateDocument](Samples/Draft/CreateDocument/) — cs vb 
- [CreateDrawingView](Samples/Draft/CreateDrawingView/) — cs vb 
- [CreateLeader](Samples/Draft/CreateLeader/) — cs vb 
- [CreateLineWithDimensions](Samples/Draft/CreateLineWithDimensions/) — cs vb 
- [CreateLinesIn45DegreeIncrements](Samples/Draft/CreateLinesIn45DegreeIncrements/) — cs vb 
- [CreatePartDrawingView](Samples/Draft/CreatePartDrawingView/) — cs vb 
- [CreateTextBoxes](Samples/Draft/CreateTextBoxes/) — cs vb 
- [DeleteAllDrawingObjects](Samples/Draft/DeleteAllDrawingObjects/) — cs vb 
- [DrawPolygon](Samples/Draft/DrawPolygon/) — cs vb 
- [ExportSheets](Samples/Draft/ExportSheets/) — cs vb 
- [ReportDrawingViews](Samples/Draft/ReportDrawingViews/) — cs vb 
- [ReportSections](Samples/Draft/ReportSections/) — cs vb 
- [ReportSheets](Samples/Draft/ReportSheets/) — cs vb 
- [ReportVariables](Samples/Draft/ReportVariables/) — cs vb 
- [SaveSheetAsEMF](Samples/Draft/SaveSheetAsEMF/) — cs vb 
- [UpdateDrawingViews](Samples/Draft/UpdateDrawingViews/) — cs vb 
- [WritePartsListsToExcel](Samples/Draft/WritePartsListsToExcel/) — cs vb 

### General

- [AddObjectsToSelectSet](Samples/General/AddObjectsToSelectSet/) — cs vb 
- [ApplicationEvents](Samples/General/ApplicationEvents/) — cs vb 
- [AttributeSetEditor](Samples/General/AttributeSetEditor/) — cs vb 
- [Automation](Samples/General/Automation/) — cpp ps 
- [ClearSelectSet](Samples/General/ClearSelectSet/) — cs vb 
- [CloseAllDocuments](Samples/General/CloseAllDocuments/) — cs vb 
- [CustomProperties](Samples/General/CustomProperties/) — cs vb 
- [DetectSettingsChange](Samples/General/DetectSettingsChange/) — cs vb 
- [EventHandling](Samples/General/EventHandling/) — cs vb 
- [GlobalParameters](Samples/General/GlobalParameters/) — cs vb 
- [MouseEvents](Samples/General/MouseEvents/) — cs vb 
- [OpenClose](Samples/General/OpenClose/) — cs vb 
- [OpenSave](Samples/General/OpenSave/) — cs vb 
- [ReportActiveSelectSet](Samples/General/ReportActiveSelectSet/) — cs vb 
- [ReportAddIns](Samples/General/ReportAddIns/) — cs vb 
- [ReportEnvironments](Samples/General/ReportEnvironments/) — cs vb 
- [ReportFileProperties](Samples/General/ReportFileProperties/) — cs vb 
- [ReportInstallData](Samples/General/ReportInstallData/) — cpp cs vb 
- [RibbonCustomization](Samples/General/RibbonCustomization/) — cs vb 
- [SaveWindowAsImage](Samples/General/SaveWindowAsImage/) — cs vb 
- [SaveWindowAsImageUsingBitBlt](Samples/General/SaveWindowAsImageUsingBitBlt/) — cs vb 
- [StressTest](Samples/General/StressTest/) — cs vb 
- [UnitsOfMeasure](Samples/General/UnitsOfMeasure/) — cs vb 

### Part

- [ComputePhysicalProperties](Samples/Part/ComputePhysicalProperties/) — cs vb 
- [CreateBsplineCurves2dByPoints](Samples/Part/CreateBsplineCurves2dByPoints/) — cs vb 
- [CreateChamferByAddEqualSetback](Samples/Part/CreateChamferByAddEqualSetback/) — cs vb 
- [CreateChamferByAddSetbackAngle](Samples/Part/CreateChamferByAddSetbackAngle/) — cs 
- [CreateChamferByAddUnequalSetback](Samples/Part/CreateChamferByAddUnequalSetback/) — cs vb 
- [CreateCircle2dByCenterRadius](Samples/Part/CreateCircle2dByCenterRadius/) — cs vb 
- [CreateDocument](Samples/Part/CreateDocument/) — cs vb 
- [CreateExtrudedSurfaceByCircles2d](Samples/Part/CreateExtrudedSurfaceByCircles2d/) — cs vb 
- [CreateFaceRotateByGeometry](Samples/Part/CreateFaceRotateByGeometry/) — cs vb 
- [CreateFaceRotateByPoints](Samples/Part/CreateFaceRotateByPoints/) — cs vb 
- [CreateFiniteExtrudedProtrusion](Samples/Part/CreateFiniteExtrudedProtrusion/) — cs vb 
- [CreateFiniteRevolvedProtrusion](Samples/Part/CreateFiniteRevolvedProtrusion/) — cs vb 
- [CreateHoleWithUserDefinedPattern](Samples/Part/CreateHoleWithUserDefinedPattern/) — cs vb 
- [CreatePolygon](Samples/Part/CreatePolygon/) — cs vb 
- [CreateRoundWithMultipleEdges](Samples/Part/CreateRoundWithMultipleEdges/) — cs vb 
- [CreateSimpleLoftedCutout](Samples/Part/CreateSimpleLoftedCutout/) — cs vb 
- [CreateSlot](Samples/Part/CreateSlot/) — cs vb 
- [CreateSuppressedFeatures](Samples/Part/CreateSuppressedFeatures/) — cs vb 
- [CreateSweptProtrusion](Samples/Part/CreateSweptProtrusion/) — cs vb 
- [CreateThickenFeatures](Samples/Part/CreateThickenFeatures/) — cs vb 
- [ExtrudedSurface](Samples/Part/ExtrudedSurface/) — cpp 
- [HealAndOptimizeBody](Samples/Part/HealAndOptimizeBody/) — cs vb 
- [MoveOrderedFeaturesToSynchronous](Samples/Part/MoveOrderedFeaturesToSynchronous/) — cs vb 
- [PlaceFeatureLibrary](Samples/Part/PlaceFeatureLibrary/) — cs vb 
- [Recompute](Samples/Part/Recompute/) — cs vb 
- [RecomputeModel](Samples/Part/RecomputeModel/) — cs vb 
- [ReportBodyFacetData](Samples/Part/ReportBodyFacetData/) — cs vb 
- [ReportBodyRange](Samples/Part/ReportBodyRange/) — cs vb 
- [ReportEdgebarFeatures](Samples/Part/ReportEdgebarFeatures/) — cs vb 
- [ReportFamilyMembers](Samples/Part/ReportFamilyMembers/) — cs vb 
- [ReportPhysicalProperties](Samples/Part/ReportPhysicalProperties/) — cs vb 
- [ReportSolidBodies](Samples/Part/ReportSolidBodies/) — cs vb 
- [ReportVariables](Samples/Part/ReportVariables/) — cs vb 
- [SaveAsJT](Samples/Part/SaveAsJT/) — cs vb 
- [ToggleModelingMode](Samples/Part/ToggleModelingMode/) — cs vb 

### RevisionManager

- [PerformRenameAction](Samples/RevisionManager/PerformRenameAction/) — cs vb 

### SheetMetal

- [ComputePhysicalProperties](Samples/SheetMetal/ComputePhysicalProperties/) — cs vb 
- [CreateBaseTab](Samples/SheetMetal/CreateBaseTab/) — cs vb 
- [CreateBaseTabByCircle](Samples/SheetMetal/CreateBaseTabByCircle/) — cs vb 
- [CreateDimple](Samples/SheetMetal/CreateDimple/) — cs vb 
- [CreateDocument](Samples/SheetMetal/CreateDocument/) — cs vb 
- [CreateEtch](Samples/SheetMetal/CreateEtch/) — cs vb 
- [CreateExtrudedCutout](Samples/SheetMetal/CreateExtrudedCutout/) — cs vb 
- [CreateHoles](Samples/SheetMetal/CreateHoles/) — cs vb 
- [CreateLoftedFlange](Samples/SheetMetal/CreateLoftedFlange/) — cs vb 
- [CreateSlot](Samples/SheetMetal/CreateSlot/) — cs vb 
- [CreateSuppressedFeatures](Samples/SheetMetal/CreateSuppressedFeatures/) — cs vb 
- [HealAndOptimizeBody](Samples/SheetMetal/HealAndOptimizeBody/) — cs vb 
- [MoveOrderedFeaturesToSynchronous](Samples/SheetMetal/MoveOrderedFeaturesToSynchronous/) — cs vb 
- [PlaceFeatureLibrary](Samples/SheetMetal/PlaceFeatureLibrary/) — cs vb 
- [Recompute](Samples/SheetMetal/Recompute/) — cs vb 
- [RecomputeModel](Samples/SheetMetal/RecomputeModel/) — cs vb 
- [ReportEdgebarFeatures](Samples/SheetMetal/ReportEdgebarFeatures/) — cs vb 
- [ReportFamilyMembers](Samples/SheetMetal/ReportFamilyMembers/) — cs vb 
- [ReportPhysicalProperties](Samples/SheetMetal/ReportPhysicalProperties/) — cs vb 
- [ReportVariables](Samples/SheetMetal/ReportVariables/) — cs vb 
- [SaveAsFlatDXF](Samples/SheetMetal/SaveAsFlatDXF/) — cs vb 
- [SaveAsJT](Samples/SheetMetal/SaveAsJT/) — cs vb 
- [ToggleModelingMode](Samples/SheetMetal/ToggleModelingMode/) — cs vb 

