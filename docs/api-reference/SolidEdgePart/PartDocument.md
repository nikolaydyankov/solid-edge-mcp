<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartDocument

## PartDocument

*dispinterface* · `{23C52E80-4698-11CE-B307-0800363A1E02}`

The data file that contains the geometry and properties for a single part.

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
| `Layers` | [Layers*](../SolidEdgeFramework/Layers.md) | read-only | Returns the Layers collection object. |
| `IsGeometricVersionDirty` | `Boolean` | read-only |  |
| `ProfileUndoSteps` | `Long` | read/write |  |
| `Variables` | `Object` | read-only | Returns the Variables collection object for the referenced document. |
| `InterpartLinks` | `Object` | read-only |  |
| `ProfileSets` | [ProfileSets*](ProfileSets.md) | read-only | Returns the ProfileSets collection object for the referenced document object. |
| `RefPlanes` | [RefPlanes*](RefPlanes.md) | read-only | Returns the RefPlanes collection object for the referenced document object. |
| `RefAxes` | [RefAxes*](RefAxes.md) | read-only | Returns the RefAxes collection object for the referenced document object. |
| `Models` | [Models*](Models.md) | read-only | Returns the Models collection object for the referenced document object. |
| `HoleDataCollection` | [HoleDataCollection*](HoleDataCollection.md) | read-only | Returns the HoleDataCollection object for the referenced document object. |
| `Sketches` | [Sketchs*](Sketchs.md) | read-only | Returns the Sketches collection object for the referenced document object. |
| `Constructions` | [Constructions*](Constructions.md) | read-only | Returns the Constructions collection object. |
| `FamilyMembers` | [FamilyMembers*](FamilyMembers.md) | read-only | Returns the FamilyMembers collection object for the referenced document object. |
| `DividedParts` | [DividedParts*](DividedParts.md) | read-only | Returns the DividedParts collection object for the referenced Part of Sheet Metal document. |
| `StudyOwner` | [StudyOwner*](StudyOwner.md) | read-only | Get Study Owner object from the document. |
| `CoordinateSystems` | [CoordinateSystems*](CoordinateSystems.md) | read-only | Represents a collection of CoordinateSystem objects. |
| `PropertyTableDefinitions` | [PropertyTableDefinitions*](PropertyTableDefinitions.md) | read-only | Returns the PropertyTableDefinitions object for the referenced document object. |
| `AttachedPropertyTables` | [AttachedPropertyTables*](AttachedPropertyTables.md) | read-only | Returns the AttachedPropertyTables object for the referenced document object. |
| `IsFeatureLibrary` | `Boolean` | read-only | Specifies whether or not the referenced PartDocument or SheetMetalDocument is a feature library. |
| `FamilyOfPartsEvents` | [FamilyOfPartsEvents*](../SolidEdgeFramework/FamilyOfPartsEvents.md) | read-only |  |
| `DividePartEvents` | [DividePartEvents*](../SolidEdgeFramework/DividePartEvents.md) | read-only | Returns the DividePartEvents object for the referenced document object. |
| `Sensors` | [Sensors*](../SolidEdgeFramework/Sensors.md) | read-only | Returns the Sensors collection object for the referenced document object. |
| `BodyCheck` | `Boolean` | read/write | Specifies whether or not the referenced document object contains a valid parasolid body. |
| `SimplifiedModels` | [SimplifiedModels*](SimplifiedModels.md) | read-only | Returns the Simplified Models collection object for the referenced document object. |
| `ViewStyles` | `Object` | read-only | Returns the ViewStyles collection object for the referenced document. |
| `FaceStyles` | `Object` | read-only | Returns the FaceStyles collection object for the referenced document. |
| `DesignBodyVisible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `ShowCurvatureCombs` | `Boolean` | read/write | Toggles the display of curvature combs for the referenced object. |
| `GeometricVersion` | `Long` | read-only | Returns a value that is incremented each time the geometry of an associated document is changed. |
| `DesignEdgebarFeatures` | [EdgebarFeatures*](EdgebarFeatures.md) | read-only |  |
| `SimplifyEdgebarFeatures` | [EdgebarFeatures*](EdgebarFeatures.md) | read-only |  |
| `PhysicalPropertiesStatus` | [PhysicalPropertiesStatusConstants](enums.md#physicalpropertiesstatusconstants) | read-only |  |
| `DimensionStyles` | [DimensionStyles*](../SolidEdgeFrameworkSupport/DimensionStyles.md) | read-only |  |
| `AdjustableDefinition` | [AdjustableDefinition*](AdjustableDefinition.md) | read-only | Returns the adjustable definition object. |
| `IsAdjustablePart` | `Boolean` | read-only | Returns whether file is adjustable or not. |
| `HardwareFile` | `Boolean` | read/write |  |
| `HasCapturedRelationships` | `Boolean` | read-only |  |
| `CapturedRelationshipCount` | `Long` | read-only |  |
| `ComponentSketches` | [ComponentSketches*](ComponentSketches.md) | read-only |  |
| `ComponentName` | `String` | read/write |  |
| `Terminals` | [Terminals*](Terminals.md) | read-only |  |
| `FamilyOfPartsExEvents` | [FamilyOfPartsExEvents*](../SolidEdgeFramework/FamilyOfPartsExEvents.md) | read-only |  |
| `LockedSketch` | `Object` | read-only |  |
| `Constraints` | [Constraints*](Constraints.md) | read-only |  |
| `UserDefinedSets` | [UserDefinedSets*](UserDefinedSets.md) | read-only |  |
| `PMI` *(hidden)* | [PMI*](../SolidEdgeFrameworkSupport/PMI.md) | read-only |  |
| `ModelingMode` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read/write |  |
| `DisableMoveToSynchronous` | `Boolean` | read/write |  |
| `LinearStyles` | `Object` | read-only | Returns the LinearStyles collection object for the referenced document. |
| `FillStyles` | `Object` | read-only | Returns the FillStyles collection object for the referenced document. |
| `HatchPatternStyles` | `Object` | read-only | Returns the HatchPatternStyles collection object for the referenced document. |
| `AutomaticTransitionToSolutionManager` | `Boolean` | read/write | Determines whether a transition will occur to solution manager automatically after a successful edit. |
| `FlatPatternModels` | [FlatPatternModels*](FlatPatternModels.md) | read-only | Returns flat pattern models collecton |
| `FlatPatternEdgebarFeatures` | [EdgebarFeatures*](EdgebarFeatures.md) | read-only |  |
| `BendTable` | [BendTable*](BendTable.md) | read-only |  |
| `IsMultiCADDriven` | `Boolean` | read-only |  |
| `InterDocumentUpdate` | [InterDocumentUpdate*](../SolidEdgeFramework/InterDocumentUpdate.md) | read-only |  |
| `Sketches3D` | [Sketches3D*](Sketches3D.md) | read-only | Returns the 3D Sketches collection object for the referenced document object. |
| `LabelWeldDataCollection` | [LabelWeldDataCollection*](LabelWeldDataCollection.md) | read-only |  |
| `CutawaysCount` | `Long` | read-only |  |
| `Blocks` | [SketchBlocks*](SketchBlocks.md) | read-only | Returns the collection of blocks in the document. |
| `OrderedBodyInSyncVisible` | `Boolean` | read/write | Sets the visibility state of the ordered body in synchronous modelling mode. |
| `PhysicalPropertiesChangeEvents` | [PhysicalPropertiesChangeEvents*](../SolidEdgeFramework/PhysicalPropertiesChangeEvents.md) | read-only | Physical properties change events. |
| `TextStyles` | `Object` | read-only | Returns the TextStyles collection object for the referenced document. |
| `TextCharStyles` | `Object` | read-only | Returns the TextCharStyles collection object for the referenced document. |
| `UpdateOnFileSave` | `Boolean` | read/write | Update On File Save Status |
| `IsFamilyOfPartsMaster` *(hidden)* | `Boolean` | read-only | Returns true if the document is the master of a family of parts. |
| `IsFamilyOfPartsMember` | `Boolean` | read-only | Returns true if the file is a member of a family of parts. |
| `GenerativeStudies` | [GenerativeStudies*](GenerativeStudies.md) | read-only | Returns the collection of Generative Design study objects. |
| `SteeringWheel` | [SteeringWheel*](../SolidEdgeFramework/SteeringWheel.md) | read-only | Get the steering wheel object's dispatch interface from the active command, if it supports it. |
| `UsedSketches` | [UsedSketches*](UsedSketches.md) | read-only | Represents a collection of UsedSketches in PartDocument. |
| `SectionViews` | [SectionViews*](../SolidEdgeFramework/SectionViews.md) | read-only | Returns the collection of SectionViews in the PartDocument. |
| `Decals` | [Decals*](Decals.md) | read-only | Represents a collection of Decal objects. |
| `IsFamilyOfPartsSource` | `Boolean` | read-only | Returns true if the document is the master of a family of parts. |
| `PartConfigurations` | [PartConfigurations*](PartConfigurations.md) | read-only | Represents a collection of Part Configurations. |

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
| `UndoTransactionCount()` | `Long` | Returns the count of available undo transactions. |
| `RedoTransactionCount()` | `Long` | Returns the count of available redo transactions. |
| `FreezeAllInterpartLinks()` | `void` |  |
| `BreakAllInterpartLinks()` | `void` |  |
| `ThawAllInterpartLinks()` | `void` |  |
| `HasInterpartLinks(pbHasInterpartLinks As Boolean*)` | `void` |  |
| `GetInContextAssemblyNameForInterpartLinks(pbstrAssemblyName As String*)` | `void` |  |
| `NewWindow([NewWindowOptions As Variant], [Environment As Variant])` | `Variant` | Creates a new window that contains the referenced document. |
| `ToggleRefPlanesDisplay(Display As Boolean)` | `void` | Controls the display of the reference planes. |
| `BindKeyToObject([in,out] ReferenceKey As SAFEARRAY(Byte)*, [out] Object As Object*)` | `void` | Binds a specified reference key to a specified Occurrence, SubOccurrence, or TopologyReference object. |
| `BindKeyToObjectEx(TopologyOnly As Boolean, [in,out] ReferenceKey As SAFEARRAY(Byte)*, [out] Object As Object*)` | `void` | Binds a specified reference key to a specified Occurrence, SubOccurrence, or TopologyReference object. |
| `QueryByProperty(QueryType As PropertyTableConstants, [TableName As Variant], [NumProps As Variant], [PropName As Variant], [PropType As Variant], [PropVal As Variant])` | `Object` | Returns a SEGenericCollection object that consists of AttachedProperty objects that match all of the query inputs. |
| `MinimumDistance(Element1 As Object, Element2 As Object, [out] Distance As Double*, [in,out] Point1 As SAFEARRAY(Double)*, [in,out] Point2 As SAFEARRAY(Double)*)` | `void` | Measures the minimum distance between two elements. |
| `Undo([NumTransactions As Variant])` | `void` | Reversed a specified number of actions. |
| `Redo([NumTransactions As Variant])` | `void` | Reapplies actions reversed via Undo. |
| `GetGlobalParameter(Parameter As PartGlobalConstants, [out] Value As Variant*)` | `void` | Returns the setting of a specified global parameter for the referenced Application or document object. |
| `SetGlobalParameter(Parameter As PartGlobalConstants, Value As Variant)` | `void` | Sets the value of a specified global parameter for the referenced Application or document object. |
| `MeasureAngle(Element1 As Object, Element2 As Object, [out] TrueAngle As Double*, [out] ApparentAngle As Double*, [Element3 As Variant])` | `void` | Measures the sharp angle between lines or planes or keypoints. |
| `NormalDistance(Element1 As Object, Element2 As Object, [out] TrueDistance As Double*, [out] ApparentDistance As Double*, [out] DeltaX As Double*, [out] DeltaY As Double*, [out] DeltaZ As Double*, [CoordinateSystem As Variant])` | `void` | Measures the normal distance between lines or planes. |
| `GetBaseStyle(BaseStyleType As PartBaseStylesConstants, [out] BaseStyle As FaceStyle**)` | `void` | Returns the base style. |
| `SetBaseStyle(BaseStyleType As PartBaseStylesConstants, BaseStyle As FaceStyle*)` | `void` | Returns the base style. |
| `ImportStyles(FileName As String, [Overwrite As Variant])` | `void` | Imports the styles from the document given by Filename into the referenced document. If Overwrite is true, any duplicate styles will be overwritten. |
| `GetContainerDocumentAndMatrixOfIPADoc([out] ContainerDocument As Object*, [in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the container document and transform matrix for an in-place-active document. |
| `GetUserPhysicalProperties([out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [out] CenterOfGravity As SAFEARRAY(Double)*, [out] CenterOfVolume As SAFEARRAY(Double)*, [out] GlobalMomentsOfInertia As SAFEARRAY(Double)*, [out] PrincipalMomentsOfInertia As SAFEARRAY(Double)*, [out] PrincipalAxes As SAFEARRAY(Double)*, [out] RadiiOfGyration As SAFEARRAY(Double)*)` | `void` | Method to get the user defined physical properties |
| `PutUserPhysicalProperties(Volume As Double*, Area As Double*, Mass As Double*, CenterOfGravity As SAFEARRAY(Double)*, CenterOfVolume As SAFEARRAY(Double)*, GlobalMomentsOfInertia As SAFEARRAY(Double)*, PrincipalMomentsOfInertia As SAFEARRAY(Double)*, PrincipalAxes As SAFEARRAY(Double)*, RadiiOfGyration As SAFEARRAY(Double)*)` | `void` | Method to set the user defined physical properties |
| `SaveBody(FileName As String, [NewDocumentType As Variant], [ParasolidVersion As Variant], [NumModelsToBeSaved As Variant], [ModelsToBeSaved As Variant])` | `void` | Saves the input bodies of the input models into the given format |
| `Recompute()` | `void` | Recalculates the relationships in the referenced object. |
| `Show([NumObjects As Variant], [Objects As Variant])` | `void` |  |
| `Hide([NumObjects As Variant], [Objects As Variant])` | `void` |  |
| `ShowOnly([NumObjects As Variant], [Objects As Variant])` | `void` |  |
| `AddMeasureVariable(Type As MeasureVariableTypeConstants, ValueType As MeasureVariableValueConstants, Geom1 As Object, Geom2 As Object, [Geom3 As Variant])` | [MeasureVariable*](MeasureVariable.md) | Returns the measure variable object. |
| `GetCapturedRelationshipInformation([out] RelationshipTypes As SAFEARRAY(CapturedRelationshipTypeConstants)*, [out] OffsetTypes As SAFEARRAY(CapturedRelationshipOffsetTypeConstants)*, [out] Offsets As SAFEARRAY(Double)*, [out] Faces As Variant*)` | `void` |  |
| `PlaceFeatureLibrary(LibName As String, RefPlane As Object, xOrigin As Double, yOrigin As Double, Zorigin As Double, [out] Features As SAFEARRAY(Object)*)` | `void` |  |
| `CreateFeatureLibrary(LibName As String, NumberOfFeatures As Long, Features As SAFEARRAY(Object)*)` | `void` |  |
| `ShowParentsAndChildren()` | `void` |  |
| `GoalSeek(NameTargetVariable As String, NameVariableToChange As String, dTargetValue As Double, dTimeLimitInSecs As Double, NumIterationsLimit As Long, [out] dTimeElapsed As Double*, [out] NumIterations As Long*, [out] TimeLimitExceeded As Boolean*, [out] IterationsLimitExceeded As Boolean*)` | `void` |  |
| `QueryByEntity(Entity As Object)` | `Object` |  |
| `DeleteEntities([in,out] EntitiesToDelete As SAFEARRAY(Object)*, [out] EntitiesNotDeleted As SAFEARRAY(Object)*)` | `void` |  |
| `SetLiveRules(LiveRule As LiveRulesConstants, bMaintain As Boolean)` | `void` | Set Live Rules |
| `GetLiveRules(LiveRule As LiveRulesConstants, [out] bMaintain As Boolean*)` | `void` | Get Live Rules |
| `SuspendLiveRules(bSuspend As Boolean)` | `void` | Suspend Live Rules |
| `RestoreLiveRules()` | `void` | Restore default Live Rules |
| `PMI_ByModelState([out] PMIObj As PMI**, [PMIModelState As PMIModelStateConstants])` | `void` | Get PMI dimensions and annotations by model state. Returns failure for invalid states. |
| `Separate(NumberOfFeatures As Long, Features As SAFEARRAY(Object)*)` | `void` |  |
| `Break(NumberOfFeatures As Long, [in,out] Features As SAFEARRAY(Object)*)` | `void` |  |
| `MoveToSynchronous(pFeatureUnk As Object, bIgnoreWarnings As Boolean, bExtendSelection As Boolean, [out] NumberOfFeaturesCausingError As Long*, [out] ErrorMessageArray As SAFEARRAY(String)*, [out] NumberOfFeaturesCausingWarning As Long*, [out] WarningMessageArray As SAFEARRAY(String)*, [out] VolumeDifference As Double*)` | `void` |  |
| `GetContainerDocumentAndOccurrenceOfIPADoc([out] ContainerDocument As Object*, [out] IPAOccurrence As Object*)` | `void` |  |
| `GetTopDocumentAndSubOccurrenceOfIPADoc([out] TopDocument As Object*, [out] IPASubOccurrence As Object*)` | `void` |  |
| `TransformToSynchronousSheetmetal(pRefFace As Object, [nEdgeNum As Long], [EdgesArray As SAFEARRAY(Object)*], [BRType As Variant], [dBRWidth As Double], [dBRLength As Double], [dBendRadius As Double], [dNeutralFactor As Double])` | `void` |  |
| `SuspendPMI(bSuspend As Boolean)` | `void` | Suspend/Relax PMI until successful edit |
| `SuspendPersistedRelationships(bSuspend As Boolean)` | `void` | Suspend/Relax Persisted Relationships until successful edit |
| `GetDefaultCutSizeValues([out] DefaultCutSizeX As Double*, [out] DefaultCutSizeY As Double*)` | `void` |  |
| `SetDefaultCutSizeValues(DefaultCutSizeX As Double, DefaultCutSizeY As Double)` | `void` |  |
| `GetMultiBodyPublishMembers([out] NumMembers As Long*, [out] Members As SAFEARRAY(Object)*, [out] AssemblyExist As Boolean*, [out] AssemblyFileName As String*, [out] AssemblyStatus As MultiBodyPublishStatusConstants*)` | `void` |  |
| `SaveMultiBodyPublishMembers(NumMembers As Long, Members As SAFEARRAY(Object)*, CreateAssembly As Boolean, FileName As String, [out] AssemblyStatus As MultiBodyPublishStatusConstants*)` | `void` |  |
| `SaveMultiBodyPublish(CreateAssemblyIfNeeded As Boolean)` | `void` |  |
| `GetRayIntersections([in,out] Bodies As SAFEARRAY(Object)*, [in,out] Origins As SAFEARRAY(Double)*, [in,out] Directions As SAFEARRAY(Double)*, NumRays As Long, Radius As Double, Offset As Double, [out] NumIntersections As Long*, [in,out] BodyIndex As SAFEARRAY(Long)*, [in,out] IntersectionPoints As SAFEARRAY(Double)*, [in,out] IntersectionNormals As SAFEARRAY(Double)*, [in,out] RayIndex As SAFEARRAY(Long)*, [in,out] Entity As SAFEARRAY(RayIntersectionEntityConstants)*, [[out] Type As Variant*])` | `void` | Returns intersection points, normal at points, intersection types and intersection information for a set of bodies and set of rays |
| `SetFrameDefineOriginAndOrientation(pOrientationLine As Object, pOriginPoint As Object)` | `void` |  |
| `GetFrameDefineOriginAndOrientation([out] ppOrientationLine As Object*, [out] ppOriginPoint As Object*)` | `void` |  |
| `DeleteFrameDefineOriginAndOrientation()` | `void` |  |
| `ActivateReflectivePlane()` | `void` |  |
| `DeActivateReflectivePlane()` | `void` |  |
| `SetReflectivePlane(ReflectivePlane As ReflectivePlaneConstants, bStatus As Boolean, dDistance As Double)` | `void` |  |
| `GetReflectivePlane(ReflectivePlane As ReflectivePlaneConstants, [out] bStatus As Boolean*, [out] dDistance As Double*)` | `void` |  |
| `SetReflectivePlaneTransparency(bStatus As Boolean, dTransparency As Int)` | `void` |  |
| `GetReflectivePlaneTransparency([out] bStatus As Boolean*, [out] dTransparency As Int*)` | `void` |  |
| `GetNumberOfParentsAndDependents(pObject As Object, [out] NumberOfParents As Int*, [out] NumberOfDependents As Int*)` | `void` | Returns the number of parents and dependents of an object. |
| `GetParentsAndDependents(pObject As Object, [out] Parents As SAFEARRAY(Object)*, [out] Dependents As SAFEARRAY(Object)*)` | `void` | Returns the parents and dependents of an object. |
| `MeasureDistance(Element1 As Object, Element2 As Object, DistanceType As MeasureDistanceTypeConstants, [out] Distance As Double*, [out] DX As Double*, [out] DY As Double*, [out] DZ As Double*, [in,out] Point1 As SAFEARRAY(Double)*, [in,out] Point2 As SAFEARRAY(Double)*)` | `void` |  |
| `MeasureAngleEx(Element1 As Object, Element2 As Object, Element3 As Object, [out] Angle1 As Double*, [out] Angle2 As Double*, [out] Angle3 As Double*, [out] Angle4 As Double*)` | `void` |  |
| `InquireElement(Element As Object, InPoint As SAFEARRAY(Double)*, CoordinateSystem As Variant, [in,out] Point As SAFEARRAY(Double)*, [out] SurfaceArea As Double*, [out] Volume As Double*, [out] Length As Double*)` | `void` |  |
| `Get3dPrintInfo([out] iNumberOfTriangles As Int*, [out] iNumberOfPoints As Int*, [out] iNumberOfEdges As Int*, [out] dMeshSurfaceArea As Double*, [out] dMeshVolume As Double*, [out] dFileSize As Double*, [out] dExportToleranceValue As Double*, [out] dSurfacePlaneAngTol As Double*, [Type As Print3DFileType])` | `void` | Returns Geometry Information of 3D print document |
| `GetParentsAndChildren(Object As Object, [out] NumParents As Long*, [in,out] Parents As SAFEARRAY(Object)*, [out] NumChildrens As Long*, [in,out] Childrens As SAFEARRAY(Object)*)` | `void` | Returns the parents and children of the object. |
| `LoadUOMPreferences(UpdateUomGlobals As Boolean)` | `void` | Loads the document UOM preferences |
| `CopytoPMI(featureObj As Object, Type As seCopytoPMIConstants)` | `void` | Copies the dimensions and annotations from profile feature as PMI in document. |
| `ArrangeDimensionsInSelectSet(dStackPitchMultiplier As Double, bAssociative As Boolean)` | `void` | Arranges the dimensions in the select set to the model range. |
| `ExtractPartFeatures(bcsvFilePath As String)` *(hidden)* | `void` | Collect features for part |
| `TransformToSyncSheetmetalByBendDeductionOrBendAllowance(pRefFace As Object, [nEdgeNum As Long], [EdgesArray As SAFEARRAY(Object)*], [BRType As Variant], [dBRWidth As Double], [dBRLength As Double], [dBendRadius As Double], [dNeutralFactor As Double], [vtBendCalculationMethod As Variant], [vtBendCalculationMethodValue As Variant])` | `void` |  |
