<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyDocument

## AssemblyDocument

*dispinterface* · `{00C6BF00-483B-11CE-951A-08003601BE52}`

A document type used exclusively for assemblies.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `FullName` | `String` | read-only | Returns the name and path of the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Parent` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the parent object for the referenced object. |
| `Path` | `String` | read-only | Returns the directory path name of the referenced document. |
| `ReadOnly` | `Boolean` | read/write | Specifies whether or not the referenced document has been opened as read-only. |
| `RoutingSlip` | `Object` | read-only | Returns the RoutingSlip object for the referenced document. |
| `SelectSet` | [SelectSet*](../SolidEdgeFramework/SelectSet.md) | read-only | Returns the current selection set for the referenced document. |
| `SummaryInfo` | `Object` | read-only | Returns a SheetSummaryInfo object to provide access to descriptive properties for the referenced document. |
| `Windows` | [Windows*](../SolidEdgeFramework/Windows.md) | read-only | Returns the Windows collection object. |
| `Properties` | `Object` | read-only | For document objects, returns the PropertiesCollection colletion object.  For Variables, sets and returns the variable properties. |
| `IsTemplate` | `Boolean` | read/write | Specifies whether or not the referenced document is a template. |
| `Status` | [DocumentStatus](../SolidEdgeFramework/enums.md#documentstatus) | read/write | Returns the status of the specified object. |
| `UnitsOfMeasure` | [UnitsOfMeasure*](../SolidEdgeFramework/UnitsOfMeasure.md) | read-only | Returns the UnitsOfMeasure object for the referenced document. |
| `ActiveSketch` | `Object` | read-only | Returns the active Sketch object. |
| `Type` | [DocumentTypeConstants](../SolidEdgeFramework/enums.md#documenttypeconstants) | read-only | Specifies the type of the object being referenced. |
| `DocumentEvents` | [DocumentEvents*](../SolidEdgeFramework/DocumentEvents.md) | read-only | Returns the DocumentEvents object for the referenced document object. |
| `RootStorage` | `IUnknown` | read-only | Returns the IUnknown pointer to the object implementing the root storage of the referenced document. |
| `AddInsStorage(Name As String, grfMode As Long)` | `IUnknown` | read-only | Returns an IUnknown pointer to the object that implements the IStorage corresponding to the add-in substorage for the referenced object. |
| `Dirty` | `Boolean` | read/write | Specifies whether or not the referenced document has been modified since the last time it was saved. |
| `AttributeQuery` | [AttributeQuery*](../SolidEdgeFramework/AttributeQuery.md) | read-only | Returns the AttributeQuery object. |
| `CreatedVersion` | `String` | read-only | Returns the version of Solid Edge that was used to create the referenced document. |
| `LastSavedVersion` | `String` | read-only | Returns the version of Solid Edge that was used the last time the referenced document was saved. |
| `HighlightSets` | [HighlightSets*](../SolidEdgeFramework/HighlightSets.md) | read-only | Returns the HighlightSets collection object for the referenced document object. |
| `InPlaceActivated` | `Boolean` | read-only | Specifies whether or not the referenced document is in-place activated. |
| `UndoSteps` | `Long` | read/write |  |
| `IsInsightFile` | `Boolean` | read-only | Returns indication of whether the file is an Insight managed file. |
| `NamedViews` | [NamedViews*](../SolidEdgeFramework/NamedViews.md) | read-only | Returns the NamedViews automation object. |
| `Variables` | `Object` | read-only | Returns the Variables collection object for the referenced document. |
| `InterpartLinks` | `Object` | read-only |  |
| `Parts` *(hidden)* | [Parts*](Parts.md) | read-only | Returns the Parts collection object for the referenced document. |
| `Relations3d` | [Relations3d*](Relations3d.md) | read-only | Returns a collection of Relations3d objects for the referenced Part. |
| `PhysicalProperties` | [PhysicalProperties*](PhysicalProperties.md) | read-only | Returns the PhysicalProperties object for the referenced document. |
| `FaceStyles` | `Object` | read-only | Returns the FaceStyles collection object for the referenced document. |
| `Occurrences` | [Occurrences*](Occurrences.md) | read-only | Returns the Occurrences collection object. |
| `AsmRefPlanes` | [AsmRefPlanes*](AsmRefPlanes.md) | read-only | Returns the AsmRefPlanes collection object. |
| `CoordinateSystems` | [CoordinateSystems*](../SolidEdgePart/CoordinateSystems.md) | read-only | Represents a collection of CoordinateSystem objects. |
| `StudyOwner` | [StudyOwner*](../SolidEdgePart/StudyOwner.md) | read-only | Get Study Owner |
| `AssemblyRecomputeEvents` | [AssemblyRecomputeEvents*](../SolidEdgeFramework/AssemblyRecomputeEvents.md) | read-only | Fires assembly recompute events. |
| `Layouts` | [Layouts*](Layouts.md) | read-only | Returns the Layouts collection object on the Assembly document. |
| `LineSegments` | [LineSegments*](LineSegments.md) | read-only | Returns the LineSegments collection object for the referenced AssemblyDocument object. |
| `Segments` | [Segments*](Segments.md) | read-only | Returns the Segments collection object for the referenced AssemblyDocument object. |
| `Sensors` | [Sensors*](../SolidEdgeFramework/Sensors.md) | read-only | Returns the Sensors collection object for the referenced document object. |
| `CutawaysCount` | `Long` | read-only | Returns the number of cutaway views associated with the referenced AssemblyDocument object. |
| `ExplosionsCount` | `Long` | read-only | Returns the number of exploded views associated with the referenced AssemblyDocument object. |
| `ArcSegments` | [ArcSegments*](ArcSegments.md) | read-only | Returns the ArcSegments collection object for the referenced AssemblyDocument object. |
| `SegmentRelations3d` | [SegmentRelations3d*](SegmentRelations3d.md) | read-only | Returns the SegmentRelations3d collection object for the referenced AssemblyDocument object. |
| `Queries` | [Queries*](Queries.md) | read-only | Returns the Queries collection object for the referenced AssemblyDocument object. |
| `RelationshipsSelectSet` | [SelectSet*](../SolidEdgeFramework/SelectSet.md) | read-only | Returns the SelectSet object for the referenced AssemblyDocument object. |
| `AssemblyFamilyMembers` | [AssemblyFamilyMembers*](AssemblyFamilyMembers.md) | read-only | Returns the AssemblyFamilyMembers collection object. |
| `IsFileFamilyByDocument` | `Boolean` | read-only | Specifies whether the referenced document is a family of assembly file. |
| `IsFileAlternatePositionByDocument` | `Boolean` | read-only |  |
| `AssemblyPatterns` | [AssemblyPatterns*](AssemblyPatterns.md) | read-only | Returns the AssemblyPatterns collection. |
| `Configurations` | [Configurations*](Configurations.md) | read-only | Returns the Configurations collection object for the referenced AssemblyDocument object. |
| `ViewStyles` | `Object` | read-only | Returns the ViewStyles collection object for the referenced document. |
| `WireRuns` | [WireRuns*](WireRuns.md) | read-only | Returns the WireRuns collection. |
| `WirePaths` | [WirePaths*](WirePaths.md) | read-only | Returns the WirePaths collection. |
| `AssemblyProperties` | [AssemblyProperties*](AssemblyProperties.md) | read-only | Returns the AssemblyProperties collection. |
| `CurveSegments` | [CurveSegments*](CurveSegments.md) | read-only | Returns the CurveSegments collection object for the referenced AssemblyDocument object. |
| `GeometricVersion` | `Long` | read-only | Retrieves the geometric version number of the assembly document. |
| `IsGeometricVersionDirty` | `Boolean` | read-only | Retrieves whether the geometric version number of the assembly document is dirty or not. |
| `DimensionStyles` | `Object` | read-only |  |
| `Layers` | [Layers*](../SolidEdgeFramework/Layers.md) | read-only | Returns the Layers collection object. |
| `VirtualComponentOccurrences` | [VirtualComponentOccurrences*](VirtualComponentOccurrences.md) | read-only | Returns the VirtualComponentOccurrences collection object for the referenced AssemblyDocument object. |
| `HidePreviousLevel` | `Boolean` | read/write |  |
| `ProfileUndoSteps` | `Long` | read/write |  |
| `IsAssemblySimplified` | `Boolean` | read-only |  |
| `IsSimplifyStateActive` | `Boolean` | read-only |  |
| `StructuralFrames` | [StructuralFrames*](StructuralFrames.md) | read-only |  |
| `HasCapturedRelationships` | `Boolean` | read-only |  |
| `AssemblyFeatures` | [AssemblyFeatures*](AssemblyFeatures.md) | read-only |  |
| `AssemblyDrivenPartFeatures` | [AssemblyDrivenPartFeatures*](AssemblyDrivenPartFeatures.md) | read-only |  |
| `CapturedRelationshipCount` | `Long` | read-only |  |
| `Pipes` | [Pipes*](Pipes.md) | read-only |  |
| `ComponentLayouts` | [ComponentLayouts*](ComponentLayouts.md) | read-only |  |
| `Paths` | [Paths*](Paths.md) | read-only | Returns the Keypoint Curves collection object for the referenced AssemblyDocument object. |
| `Harnesses` | [Harnesses*](Harnesses.md) | read-only |  |
| `LabelWeldDataCollection` | [LabelWeldDataCollection*](../SolidEdgePart/LabelWeldDataCollection.md) | read-only |  |
| `WeldmentAssembly` | `Boolean` | read/write |  |
| `WeldmentAssemblyBeadMaterial` | `String` | read/write |  |
| `WeldmentAssemblyBeadDensity` | `Double` | read/write |  |
| `ActivateSimplifiedAssembly` *(hidden)* | `Boolean` | read/write |  |
| `HoleDataCollection` | [HoleDataCollection*](../SolidEdgePart/HoleDataCollection.md) | read-only |  |
| `AssemblyBodies` | [AssemblyBodies*](AssemblyBodies.md) | read-only |  |
| `Zones` | [Zones*](Zones.md) | read-only |  |
| `FastenerSystems` | [FastenerSystems*](FastenerSystems.md) | read-only | Represents Fastener Systems. |
| `AssemblyGroups` | [AssemblyGroups*](AssemblyGroups.md) | read-only |  |
| `PMI` *(hidden)* | `Object` | read-only |  |
| `DisplayName` | `String` | read-only | Display Name - includes member name for FOA assembly documents |
| `ItemNumbers` | [ItemNumbers*](ItemNumbers.md) | read-only |  |
| `Constructions` | [Constructions*](../SolidEdgePart/Constructions.md) | read-only |  |
| `LinearStyles` | `Object` | read-only | Returns the LinearStyles collection object for the referenced document. |
| `FillStyles` | `Object` | read-only | Returns the FillStyles collection object for the referenced document. |
| `HatchPatternStyles` | `Object` | read-only | Returns the HatchPatternStyles collection object for the referenced document. |
| `AssemblyFamilyEvents` | [AssemblyFamilyEvents*](../SolidEdgeFramework/AssemblyFamilyEvents.md) | read-only |  |
| `AssemblyFamilyEvents2` | [AssemblyFamilyEvents2*](../SolidEdgeFramework/AssemblyFamilyEvents2.md) | read-only |  |
| `SectionViews` | [SectionViews*](../SolidEdgeFramework/SectionViews.md) | read-only | Returns the collection of SectionViews in the AssemblyDocument. |
| `IsMultiCADDriven` | `Boolean` | read-only |  |
| `AssemblyCopies` | [AssemblyCopies*](AssemblyCopies.md) | read-only |  |
| `AssemblyMirrors` | [AssemblyMirrors*](AssemblyMirrors.md) | read-only |  |
| `SimplifiedAssemblies` | [SimplifiedAssemblies*](SimplifiedAssemblies.md) | read-only | Returns the collection of simplified Assemblies |
| `AssemblyChangeEvents` | [AssemblyChangeEvents*](../SolidEdgeFramework/AssemblyChangeEvents.md) | read-only | Fires assembly change event. |
| `AssemblyConfigurationChangeEvents` | [AssemblyConfigurationChangeEvents*](../SolidEdgeFramework/AssemblyConfigurationChangeEvents.md) | read-only | Fires assembly configuration change event. |
| `InterDocumentUpdate` | [InterDocumentUpdate*](../SolidEdgeFramework/InterDocumentUpdate.md) | read-only |  |
| `Sketches3D` | [Sketches3D*](../SolidEdgePart/Sketches3D.md) | read-only | Returns the 3D Sketches collection object for the referenced document object. |
| `ActiveConfiguration` | `String` | read-only |  |
| `Blocks` | [SketchBlocks*](../SolidEdgePart/SketchBlocks.md) | read-only | Returns the collection of blocks in the document. |
| `AssemblyPhysicalPropertiesChangeEvents` | [AssemblyPhysicalPropertiesChangeEvents*](../SolidEdgeFramework/AssemblyPhysicalPropertiesChangeEvents.md) | read-only | Fires assembly physical properties change event. |
| `TextStyles` | `Object` | read-only | Returns the TextStyles collection object for the referenced document. |
| `TextCharStyles` | `Object` | read-only | Returns the TextCharStyles collection object for the referenced document. |
| `SteeringWheel` | [SteeringWheel*](../SolidEdgeFramework/SteeringWheel.md) | read-only | Get the steering wheel object's dispatch interface from the active command, if it supports it. |
| `PerformanceMode` | `Boolean` | read/write | Toggles assembly performance mode setting. |
| `HasMissingFiles` | `Boolean` | read-only | Returns True if assembly document has missing files. |
| `InternalComponents` | [InternalComponents*](InternalComponents.md) | read-only | Returns the internal components collection from the assembly document. |
| `EndCaps` | [EndCaps*](EndCaps.md) | read-only |  |
| `Decals` | [Decals*](../SolidEdgePart/Decals.md) | read-only | Represents a collection of Decal objects. |
| `AsmCADDirects` | [AsmCADDirects*](AsmCADDirects.md) | read-only | Returns CADDirects Collection |
| `ModelingInAssembly` | `Boolean` | read-only |  |
| `AssemblyPreview` | `Boolean` | read-only | Returns true if viewing in Assembly Preview |
| `ReferencePointClouds` | [ReferencePointClouds*](../SolidEdgePart/ReferencePointClouds.md) | read-only | Represents a collection of ReferencePointCloud objects. |
| `ProfileSets` | [ProfileSets*](../SolidEdgePart/ProfileSets.md) | read-only | Returns the ProfileSets collection object for the referenced document object. |
| `AssemblyModel` | [Model*](../SolidEdgePart/Model.md) | read-only | Returns the model associated with enhanced assembly features. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Activate()` | `void` | Makes the referenced object the active one. |
| `Close([SaveChanges As Variant], [FileName As Variant], [RouteWorkbook As Variant])` | `void` | Closes the referenced object. |
| `PrintOut([Printer As Variant], [NumCopies As Variant], [Orientation As Variant], [PaperSize As Variant], [Scale As Variant], [PrintToFile As Variant], [OutputFileName As Variant], [PrintRange As Variant], [Sheets As Variant], [ColorAsBlack As Variant], [Collate As Variant])` | `void` | Prints the contents of the referenced object. |
| `Save()` | `void` | Saves the referenced object. |
| `SaveAs(NewName As String, [IsATemplate As Variant], [FileFormat As Variant], [ReadOnlyEnforced As Variant], [ReadOnlyRecommended As Variant], [NewStatus As Variant], [CreateBackup As Variant], [UpdateLinkInContainer As Variant], [UpdateAllLinksInContainer As Variant])` | `void` | Saves the referenced document to a new name, directory, or format. |
| `SaveCopyAs(Name As String)` | `void` | Saves a copy of the referenced document to a file without modifying the open document. |
| `SaveAsJT(NewName As String, [Include_PreciseGeom As Variant], [Prod_Structure_Option As Variant], [Export_PMI As Variant], [Export_CoordinateSystem As Variant], [Export_3DBodies As Variant], [NumberofLODs As Variant], [JTFileUnit As Variant], [Write_Which_Files As Variant], [Use_Simplified_TopAsm As Variant], [Use_Simplified_SubAsm As Variant], [Use_Simplified_Part As Variant], [EnableDefaultOutputPath As Variant], [IncludeSEProperties As Variant], [Export_VisiblePartsOnly As Variant], [Export_VisibleConstructionsOnly As Variant], [RemoveUnsafeCharacters As Variant], [ExportSEPartFileAsSingleJTFile As Variant])` | `void` | Saves the referenced document to JT format with specified options. |
| `SaveAsBIDM(FilePath As String, DocumentNumber As String, Revision As String, Title As String)` | `String` | Saves the referenced document to a new name using document number and revision. |
| `ReviseBIDM(FilePath As String, Revision As String, Title As String)` | `String` | Revise the referenced document to a new name using revision. |
| `SendMail([Recipients As Variant], [Subject As Variant], [ReturnReceipt As Variant])` | `void` | Distributes the referenced document using the installed electronic mail system. |
| `EditProperties()` | `void` | Displays the EditProperties dialog box to allow the user to interactively set and view various properties of the referenced document object. |
| `SeekWriteAccess([out] WriteAccess As Boolean*)` | `void` | Seeks write access to the document if it is available. |
| `CreatePreview()` | `void` |  |
| `SeekReadOnlyAccess([out] ReadOnlyAccess As Boolean*)` | `void` |  |
| `ImportStyles2(StyleType As seStyleTypeConstants, bReplace As Boolean, pSrcDocument As Object)` | `void` | Copies styles of the specified type from the specified document. If bReplace is False, only styles that do not already exist will be copied. |
| `GetRegisteredCustomPropertiesBiDM([out] varPropInfo As Variant*)` | `void` | Returns all registered custom property information for active document. |
| `SaveAsWithCustomPropertiesBIDM(FilePath As String, DocumentNumber As String, Revision As String, Title As String, varPropInfo As Variant)` | `String` | Saves the referenced document to a new name using document number and revision and set custom properties. |
| `ReviseWithCustomPropertiesBIDM(FilePath As String, Revision As String, Title As String, varPropInfo As Variant)` | `String` | Revise the referenced document to a new name using revision and set custom properties. |
| `SaveAsPRC(FileName As String)` | `void` | Saves the referenced document to PRC format. |
| `FreezeAllInterpartLinks()` | `void` |  |
| `BreakAllInterpartLinks()` | `void` |  |
| `ThawAllInterpartLinks()` | `void` |  |
| `HasInterpartLinks(pbHasInterpartLinks As Boolean*)` | `void` |  |
| `GetInContextAssemblyNameForInterpartLinks(pbstrAssemblyName As String*)` | `void` |  |
| `NewWindow([NewWindowOptions As Variant], [Environment As Variant])` | `Variant` | Creates a new window that contains the referenced document. |
| `NewNavigatorWindow()` | `void` | creates a Pathfinder window for the referenced AssemblyDocument object. |
| `CreateReference(Occurrence As Occurrence*, Entity As Variant)` | `Object` | Returns the Reference object created for the given ReferenceKey. |
| `CheckInterference(NumElementsSet1 As Long, Set1 As SAFEARRAY(Object)*, [out] Status As InterferenceStatusConstants*, [ComparisonMethod As Variant], [NumElementsSet2 As Variant], [Set2 As Variant], [AddInterferenceAsOccurrence As Variant], [ReportFilename As Variant], [ReportType As Variant], [[out] NumInterferences As Variant*], [[in,out] InterferingPartsSet1 As Variant*], [[in,out] InterferingPartsOtherSet As Variant*], [[in,out] ConfirmedInterference As Variant*], [[out] InterferenceOccurrence As Variant*], [IgnoreThreadInterferences As Variant])` | `void` | Checks to see whether two selections share the same space. |
| `BindKeyToObject([in,out] ReferenceKey As SAFEARRAY(Byte)*, [out] Object As Object*)` | `void` | Binds a specified reference key to a specified Occurrence, SubOccurrence, or TopologyReference object. |
| `MinimumDistance(Element1 As Object, Element2 As Object, [out] Distance As Double*, [in,out] Point1 As SAFEARRAY(Double)*, [in,out] Point2 As SAFEARRAY(Double)*)` | `void` | Measures the minimum distance between two elements. |
| `GetGlobalParameter(Parameter As AssemblyGlobalConstants, [out] Value As Variant*)` | `void` | Returns the setting of a specified global parameter for the referenced Application or document object. |
| `SetGlobalParameter(Parameter As AssemblyGlobalConstants, Value As Variant)` | `void` | Sets the value of a specified global parameter for the referenced Application or document object. |
| `CreateFamilyFile(FirstMemberName As String, SecondMemberName As String, bCreateAlternatePosition As Boolean)` | `void` | Creates a family of assemblies or alternate position assembly file with two members. |
| `DisperseSubassembly(Subassembly As Object, bAllOccurrences As Boolean)` | `void` | Moves the occurrences from the specified subassembly up one level. |
| `TransferOccurrences(OccurrencesToTransfer As SAFEARRAY(Object)*, [Subassembly As Variant])` | `void` | Transfers occurrences to a different subassembly. |
| `BundleOccurrences(OccurrencesToTransfer As SAFEARRAY(Object)*, OccurrenceFileName As String, [TemplateFileName As Variant], [Subassembly As Variant])` | [Occurrence*](Occurrence.md) | Creates a new file and places it in the assembly document with a grounded constraint at a position coincident with the assembly origin. |
| `MeasureAngle(Element1 As Object, Element2 As Object, [out] TrueAngle As Double*, [out] ApparentAngle As Double*, [Element3 As Variant])` | `void` | Measures the sharp angle between lines or planes or keypoints. |
| `NormalDistance(Element1 As Object, Element2 As Object, [out] TrueDistance As Double*, [out] ApparentDistance As Double*, [out] DeltaX As Double*, [out] DeltaY As Double*, [out] DeltaZ As Double*, [CoordinateSystem As Variant])` | `void` | Measures the normal distance between lines or planes. |
| `ImportStyles(FileName As String, [Overwrite As Variant])` | `void` | Imports the face styles from the given filename into the referenced document. If the optional variable Overwrite is true, styles with duplicate names will be overwritten. |
| `GenerateWireReport(ReportType As AssemblyReportTypeConstants, FileNameToSaveReport As Variant, FieldsToGenerate As Int)` | `void` | Generates a wire report for the referenced object. |
| `ActivateAll()` | `void` | Activates all links in the referenced AssemblyDocument object. |
| `UpdateAll()` | `void` | Updates all links in the referenced AssemblyDocument object. |
| `GetContainerDocumentAndMatrixOfIPADoc([out] ContainerDocument As Object*, [in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the container document and transform matrix for an in-place-active document. |
| `CopySketch(SourceLayoutOrSketch As Object, TargetPartOrAssembly As Object, bAssociativeCopy As Boolean, [[out] pvCopySketchErrorStatus As Variant*])` | `void` | Copies the source layout or sketch into the target part or assembly either associatively or nonassociatively. |
| `AddMeasureVariable(Type As MeasureVariableTypeConstants, ValueType As MeasureVariableValueConstants, Geom1 As Object, Geom2 As Object, [Geom3 As Variant])` | [MeasureVariable*](../SolidEdgePart/MeasureVariable.md) | Returns the measure variable object. |
| `PublishVirtualComponents()` | `void` | Publishes the virtual components for the referenced AssemblyDocument object. |
| `CreateOrEditSimplifiedAssembly(NumOccurrenceExclude As Long, OccurrenceExclude As SAFEARRAY(Object)*, dExcludeRangeRatio As Double, NumOccurrenceInclude As Long, OccurrenceInclude As SAFEARRAY(Object)*)` *(hidden)* | `void` |  |
| `GetSimplifiedAssemblyInputs([out] NumOccurrenceExclude As Long*, [in,out] OccurrenceExclude As SAFEARRAY(Object)*, [out] dExcludeRangeRatio As Double*, [out] NumOccurrenceInclude As Long*, [in,out] OccurrenceInclude As SAFEARRAY(Object)*)` *(hidden)* | `void` |  |
| `UpdateSimplifiedAssembly()` *(hidden)* | `void` |  |
| `DeleteSimplifiedAssembly()` *(hidden)* | `void` |  |
| `SaveSimplifiedAssemblyAs(SaveFileName As String)` *(hidden)* | `void` |  |
| `GetCapturedRelationshipInformation([out] RelationshipTypes As SAFEARRAY(CapturedRelationshipTypeConstants)*, [out] OffsetTypes As SAFEARRAY(CapturedRelationshipOffsetTypeConstants)*, [out] Offsets As SAFEARRAY(Double)*, [out] Faces As Variant*)` | `void` |  |
| `UpdateDocument([FutureUse1 As Variant], [FutureUse2 As Variant])` | `void` |  |
| `GetBaseStyle(BaseStyleType As AssemblyBaseStylesConstants, [out] BaseStyle As FaceStyle**)` | `void` |  |
| `SetBaseStyle(BaseStyleType As AssemblyBaseStylesConstants, BaseStyle As FaceStyle*)` | `void` |  |
| `SaveModelAs(Occurrence As Object, SaveFileName As String)` | `void` |  |
| `GenerateWireHarnessReport(ReportType As AssemblyWireHarnessReportTypeConstants, [FileNameToSaveReport As Variant], [Selection As Variant], [Window As Variant], [NumberOfReportProperties As Variant], [AssemblyReportProperties As Variant], [NumberOfSortItems As Variant], [SortProperties As Variant], [SortOrder As Variant], [Justification As Variant], [UpdateTemplate As Variant])` | `void` |  |
| `CreateReference2(Object As Object, Entity As Variant)` | `Object` |  |
| `UpdatePathfinder(UpdateType As AssemblyPathfinderUpdateConstants)` | `void` |  |
| `UpdateStructureCache(UpdateType As UpdateStructureCacheConstants)` | `void` |  |
| `DeleteStructureCache()` | `void` |  |
| `CheckInterference2(NumElementsSet1 As Long, Set1 As SAFEARRAY(Object)*, [out] Status As InterferenceStatusConstants*, [ComparisonMethod As Variant], [NumElementsSet2 As Variant], [Set2 As Variant], [AddInterferenceAsOccurrence As Variant], [ReportFilename As Variant], [ReportType As Variant], [[out] NumInterferences As Variant*], [[in,out] InterferingPartsSet1 As Variant*], [[in,out] InterferingPartsOtherSet As Variant*], [[in,out] ConfirmedInterference As Variant*], [[out] InterferenceOccurrence As Variant*], [IgnoreSameNominalDiaConstant As Variant], [IgnoreNonThreadVsThreadConstant As Variant])` | `void` |  |
| `CheckInterference3(NumElementsSet1 As Long, Set1 As SAFEARRAY(Object)*, [out] Status As InterferenceStatusConstants*, [ComparisonMethod As Variant], [NumElementsSet2 As Variant], [Set2 As Variant], [AddInterferenceAsOccurrence As Variant], [ReportFilename As Variant], [ReportType As Variant], [[out] NumInterferences As Variant*], [[in,out] InterferingPartsSet1 As Variant*], [[in,out] InterferingPartsOtherSet As Variant*], [[in,out] ConfirmedInterference As Variant*], [[out] InterferenceOccurrence As Variant*], [IgnoreSameNominalDiaConstant As Variant], [IgnoreNonThreadVsThreadConstant As Variant], [bAllowConstructions As Boolean], [bShowInterferenceVolume As Boolean])` | `void` |  |
| `TranslateMultipleOccurrences(lNumberOfOccurrences As Long, Occurrences As SAFEARRAY(IUnknown)*, MoveType As MoveMultipleMoveTypeConstants, RelationshipMaintenance As MoveMultipleRelationshipConstants, FromX As Double, FromY As Double, FromZ As Double, ToX As Double, ToY As Double, ToZ As Double, [out] MovedOrCopiedOccurrences As Variant*)` | `void` |  |
| `RotateMultipleOccurrences(lNumberOfOccurrences As Long, Occurrences As SAFEARRAY(IUnknown)*, MoveType As MoveMultipleMoveTypeConstants, RelationshipMaintenance As MoveMultipleRelationshipConstants, AxisX As Double, AxisY As Double, AxisZ As Double, Angle As Double, [out] MovedOrCopiedOccurrences As Variant*)` | `void` |  |
| `GoalSeek(NameTargetVariable As String, NameVariableToChange As String, dTargetValue As Double, dTimeLimitInSecs As Double, NumIterationsLimit As Long, [out] dTimeElapsed As Double*, [out] NumIterations As Long*, [out] TimeLimitExceeded As Boolean*, [out] IterationsLimitExceeded As Boolean*)` | `void` |  |
| `PMI_ByModelState([out] PMIObj As Object*, [PMIModelState As PMIModelStateConstants])` | `void` | Get PMI dimensions and annotations by model state. Returns failure for invalid states. |
| `GetContainerDocumentAndOccurrenceOfIPADoc([out] ContainerDocument As Object*, [out] IPAOccurrence As Object*)` | `void` |  |
| `GetTopDocumentAndSubOccurrenceOfIPADoc([out] TopDocument As Object*, [out] IPASubOccurrence As Object*)` | `void` |  |
| `Range([out] x_min As Double*, [out] y_min As Double*, [out] z_min As Double*, [out] x_max As Double*, [out] y_max As Double*, [out] z_max As Double*)` | `void` |  |
| `ReplaceComponents(TargetComponents As SAFEARRAY(Object)*, ReplacementFilePath As String, ConstraintReplacementOption As ConstraintReplacementConstants)` | `void` |  |
| `PathfinderScrollToSelection()` | `void` | Scrolls the pathfinder to the selection if the doc is active |
| `MeasureDistance(Element1 As Object, Element2 As Object, DistanceType As MeasureDistanceTypeConstants, [out] Distance As Double*, [out] DX As Double*, [out] DY As Double*, [out] DZ As Double*, [in,out] Point1 As SAFEARRAY(Double)*, [in,out] Point2 As SAFEARRAY(Double)*)` | `void` |  |
| `MeasureAngleEx(Element1 As Object, Element2 As Object, Element3 As Object, [out] Angle1 As Double*, [out] Angle2 As Double*, [out] Angle3 As Double*, [out] Angle4 As Double*)` | `void` |  |
| `InquireElement(Element As Object, InPoint As SAFEARRAY(Double)*, CoordinateSystem As Variant, [in,out] Point As SAFEARRAY(Double)*, [out] SurfaceArea As Double*, [out] Volume As Double*, [out] Length As Double*)` | `void` |  |
| `GetDrivenDrivingInfo(Element As Object, [out] DrivenOccurrencesArray As Variant*, [out] DrivingOccurrencesArray As Variant*)` | `void` |  |
| `CreateCloneComponents(ComponentsToClone As SAFEARRAY(Object)*, ReferenceGeometryFaces As SAFEARRAY(Object)*, CloneEnviornment As SAFEARRAY(Object)*, CloneOptions As CloneComponentOptions, bCreateGroup As Boolean, CloneMatchType As CloneMatchTypeOptions, [out] ErrorStatus As Long*)` | `void` | Creates clones of the selected components with respect to selected faces. |
| `Get3dPrintInfo([out] iNumberOfTriangles As Int*, [out] iNumberOfPoints As Int*, [out] iNumberOfEdges As Int*, [out] dMeshSurfaceArea As Double*, [out] dMeshVolume As Double*, [out] dFileSize As Double*, [out] dExportToleranceValue As Double*, [out] dSurfacePlaneAngTol As Double*, [Type As Print3DFileType])` | `void` |  |
| `PublishVirtualComponentsBIDM(ListOfDocumentNumbers As Variant, ListOfRevisionIDs As Variant, [ListOfTitles As Variant])` | `void` | Add Virtual Component Occurrence Structure with provided document Number and revision ID and then Publishes the virtual components for the referenced AssemblyDocument object. |
| `LoadUOMPreferences(UpdateUomGlobals As Boolean)` | `void` | Loads the document UOM preferences |
| `SaveModelAsBiDM(Occurrence As Object, FilePath As String, DocumentNumber As String, Revision As String, Title As String)` | `String` | Save as the model as per given document Number and revision ID. |
| `GetMissingFilesInfo([out] missingFilesAndObjects As Variant*)` | `void` | Return a two dimensional array. 0th (first dimension) element is Missing File Path, and 1st (second dimension) element is the array of corresponding Missing Objects. |
| `CopytoPMI(featureObj As Object, Type As seCopytoPMIConstants)` | `void` | Copies the dimensions and annotations from profile feature as PMI in document. |
| `DragComponentTranslation(OccurrenceToDrag As Object, AnalysisOption As DragComponentAnalysisOptionConstants, CollisionOption As DragComponentCollisionOptionConstants, Distance As Double, ConsiderMovingParts As Boolean, ConsiderInactiveParts As Boolean, MoveGroundedParts As Boolean, DirectionX As Double, DirectionY As Double, DirectionZ As Double, [Sensitivity As Double], [EdgeOrAxis As Object], [[out] CollisionFound As Boolean*], [[out] CollidingPart As SAFEARRAY(Object)*])` | `void` | Returns True if collision occurs |
| `DragComponentRotation(OccurrenceToDrag As Object, AnalysisOption As DragComponentAnalysisOptionConstants, CollisionOption As DragComponentCollisionOptionConstants, Angle As Double, ConsiderMovingParts As Boolean, ConsiderInactiveParts As Boolean, MoveGroundedParts As Boolean, DirectionX As Double, DirectionY As Double, DirectionZ As Double, [Sensitivity As Double], [EdgeOrAxis As Object], [[out] CollisionFound As Boolean*], [[out] CollidingPart As SAFEARRAY(Object)*])` | `void` | Returns True if collision occurs |
| `BeginCachedSolve()` | `void` | Begins cached solve of assembly constraint values. |
| `EndCachedSolve()` | `void` | Ends cached solve of assembly constraint values. |
| `SetSuppressComponent(OccurrenceToSuppress As Object, [out] SuppressComponent As SuppressComponent**)` | `void` | Set suppressed state on components. |
| `GetSuppressedComponents(ComponentType As AssemblyComponentTypeConstants, [out] SuppressedComponentCount As Long*, [out] SuppressedComponents As SAFEARRAY(Object)*)` | `void` | Get all the suppressed components in the assebly document |
| `CheckInterference4(NumElementsSet1 As Long, Set1 As SAFEARRAY(Object)*, [out] Status As InterferenceStatusConstants*, [ComparisonMethod As Variant], [NumElementsSet2 As Variant], [Set2 As Variant], [AddInterferenceAsOccurrence As Variant], [ReportFilename As Variant], [ReportType As Variant], [[out] NumInterferences As Variant*], [[in,out] InterferingPartsSet1 As Variant*], [[in,out] InterferingPartsOtherSet As Variant*], [[in,out] ConfirmedInterference As Variant*], [[out] InterferenceOccurrence As Variant*], [IgnoreSameNominalDiaConstant As Variant], [IgnoreNonThreadVsThreadConstant As Variant], [ShowIntersectionVolume As Boolean])` | `void` |  |
| `AutoExplode(AutoExplodeSelectionType As AutoExplodeSelectionTypeConstants, BindAllSubassemblies As Boolean, ExplodeTechnique As AutoExplodeTechniqueConstants, [out] ErrorCode As String*, [SpreadDistance As Double], [Subassembly As Object])` | `void` | Returns error code if any error occurs otherwise returns operation successful message |
| `EditAssembly()` | `void` | Exit Assembly Preview and load assembly for editing. |
| `EditAssemblyWithOptions(ePartActivation As AssemblyFileOpenPartActivationOptions, ePartSimplification As AssemblyFileOpenSimplificationOptions, eSubassemblySimplification As AssemblyFileOpenSimplificationOptions, eActivateChangedParts As AssemblyFileOpenActivateChangedPartOptions)` | `void` | Exit Assembly Preview and load assembly for editing. |
| `PublishInternalComponents(bstrFileLocation As String, [bstrPartTemplatePath As String], [bstrSheetmetalTemplatePath As String], [bstrAsmTemplatePath As String], [bstrMaterial As String])` | `void` | Publish Internal Components. |
| `ArrangeDimensionsInSelectSet(dStackPitchMultiplier As Double, bAssociative As Boolean)` | `void` | Arranges the dimensions in the select set to the model range. |
| `ApplyFeatureStyleOverride(FeatureToApplyFaceStyleOverride As Object, eStyleContantType As AssemblyFaceStyleOverrideConstants, bstrStyleName As String)` | `void` |  |
| `GetFeatureStyleOverride(FeatureToGetFaceStyleOverride As Object, [out] peStyleContantType As AssemblyFaceStyleOverrideConstants*, [out] plStyleID As Long*)` | `void` |  |
| `GetAssemblyFeaturePresence([out] peAssemblyFeaturePresence As AssemblyFeaturePresenceConstants*)` | `void` | Returns the type of Assembly Feature present in the Assembly Document - None, Legacy, or Enhanced. |
