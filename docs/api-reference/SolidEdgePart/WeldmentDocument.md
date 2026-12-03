<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldmentDocument

## WeldmentDocument

*dispinterface* · `{98CCDF9C-213B-11D4-B64C-00C04F79B2BF}`

The data file that contains the geometry and properties for a single Sheet Metal part.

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
| `WeldmentModels` | [WeldmentModels*](WeldmentModels.md) | read-only | Returns the WeldmentModels collection object. |
| `HoleDataCollection` | [HoleDataCollection*](HoleDataCollection.md) | read-only | Returns the HoleDataCollection object for the referenced document object. |
| `Sketches` | [Sketchs*](Sketchs.md) | read-only | Returns the Sketches collection object for the referenced document object. |
| `Constructions` | [Constructions*](Constructions.md) | read-only | Returns the Constructions collection object. |
| `CoordinateSystems` | [CoordinateSystems*](CoordinateSystems.md) | read-only | Represents a collection of CoordinateSystem objects. |
| `PropertyTableDefinitions` | [PropertyTableDefinitions*](PropertyTableDefinitions.md) | read-only | Returns the PropertyTableDefinitions object for the referenced document object. |
| `AttachedPropertyTables` | [AttachedPropertyTables*](AttachedPropertyTables.md) | read-only | Returns the AttachedPropertyTables object for the referenced document object. |
| `IsFeatureLibrary` | `Boolean` | read-only | Specifies whether or not the referenced PartDocument or SheetMetalDocument is a feature library. |
| `Sensors` | [Sensors*](../SolidEdgeFramework/Sensors.md) | read-only | Returns the Sensors collection object for the referenced document object. |
| `ViewStyles` | `Object` | read-only | Returns the ViewStyles collection object for the referenced document. |
| `FaceStyles` | `Object` | read-only | Returns the FaceStyles collection object for the referenced document. |
| `GeometricVersion` | `Long` | read-only | Returns a value that is incremented each time the geometry of an associated document is changed. |
| `DesignEdgebarFeatures` | [EdgebarFeatures*](EdgebarFeatures.md) | read-only |  |
| `PhysicalPropertiesStatus` | [PhysicalPropertiesStatusConstants](enums.md#physicalpropertiesstatusconstants) | read-only |  |
| `DimensionStyles` | [DimensionStyles*](../SolidEdgeFrameworkSupport/DimensionStyles.md) | read-only |  |
| `HasCapturedRelationships` | `Boolean` | read-only |  |
| `CapturedRelationshipCount` | `Long` | read-only |  |
| `ComponentSketches` | [ComponentSketches*](ComponentSketches.md) | read-only |  |
| `UpdateOnFileSave` | `Boolean` | read/write | Update On File Save Status |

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
| `QueryByProperty(QueryType As PropertyTableConstants, [TableName As Variant], [NumProps As Variant], [PropName As Variant], [PropType As Variant], [PropVal As Variant])` | `Object` | Returns an AttachedPropertyTables collection that consists of AttachedPropertyTable objects that match all of the query inputs. |
| `MinimumDistance(Element1 As Object, Element2 As Object, [out] Distance As Double*, [in,out] Point1 As SAFEARRAY(Double)*, [in,out] Point2 As SAFEARRAY(Double)*)` | `void` | Measures the minimum distance between two elements. |
| `Undo([NumTransactions As Variant])` | `void` | Reversed a specified number of actions. |
| `Redo([NumTransactions As Variant])` | `void` | Reapplies actions reversed via Undo. |
| `GetGlobalParameter(Parameter As WeldmentGlobalConstants, [out] Value As Variant*)` | `void` | Returns the setting of a specified global parameter for the referenced Application or document object. |
| `SetGlobalParameter(Parameter As WeldmentGlobalConstants, Value As Variant)` | `void` | Sets the value of a specified global parameter for the referenced Application or document object. |
| `MeasureAngle(Element1 As Object, Element2 As Object, [out] TrueAngle As Double*, [out] ApparentAngle As Double*, [Element3 As Variant])` | `void` | Measures the sharp angle between lines or planes or keypoints. |
| `NormalDistance(Element1 As Object, Element2 As Object, [out] TrueDistance As Double*, [out] ApparentDistance As Double*, [out] DeltaX As Double*, [out] DeltaY As Double*, [out] DeltaZ As Double*, [CoordinateSystem As Variant])` | `void` | Measures the normal distance between lines or planes. |
| `GetBaseStyle(BaseStyleType As PartBaseStylesConstants, [out] BaseStyle As FaceStyle**)` | `void` | Returns the base style. |
| `SetBaseStyle(BaseStyleType As PartBaseStylesConstants, BaseStyle As FaceStyle*)` | `void` | Sets the base style. |
| `ImportStyles(FileName As String, [Overwrite As Variant])` | `void` | Imports the styles from the document given by Filename into the referenced document. If Overwrite is true, any duplicate styles will be overwritten. |
| `GetContainerDocumentAndMatrixOfIPADoc([out] ContainerDocument As Object*, [in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the container document and transform matrix for an in-place-active document. |
| `GetUserPhysicalProperties([out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [out] CenterOfGravity As SAFEARRAY(Double)*, [out] CenterOfVolume As SAFEARRAY(Double)*, [out] GlobalMomentsOfInertia As SAFEARRAY(Double)*, [out] PrincipalMomentsOfInertia As SAFEARRAY(Double)*, [out] PrincipalAxes As SAFEARRAY(Double)*, [out] RadiiOfGyration As SAFEARRAY(Double)*)` | `void` | Method to get the user defined physical properties |
| `PutUserPhysicalProperties(Volume As Double*, Area As Double*, Mass As Double*, CenterOfGravity As SAFEARRAY(Double)*, CenterOfVolume As SAFEARRAY(Double)*, GlobalMomentsOfInertia As SAFEARRAY(Double)*, PrincipalMomentsOfInertia As SAFEARRAY(Double)*, PrincipalAxes As SAFEARRAY(Double)*, RadiiOfGyration As SAFEARRAY(Double)*)` | `void` | Method to set the user defined physical properties |
| `SaveBody(FileName As String, [NewDocumentType As Variant], [ParasolidVersion As Variant], [NumModelsToBeSaved As Variant], [ModelsToBeSaved As Variant])` | `void` | Saves the input bodies of the input models into the given format |
| `Recompute()` | `void` | Recalculates the relationships in the referenced object. |
| `Show([NumObjects As Variant], [Objects As Variant])` | `void` |  |
| `Hide([NumObjects As Variant], [Objects As Variant])` | `void` |  |
| `ShowOnly([NumObjects As Variant], [Objects As Variant])` | `void` |  |
| `GetCapturedRelationshipInformation([out] RelationshipTypes As SAFEARRAY(CapturedRelationshipTypeConstants)*, [out] OffsetTypes As SAFEARRAY(CapturedRelationshipOffsetTypeConstants)*, [out] Offsets As SAFEARRAY(Double)*, [out] Faces As Variant*)` | `void` |  |
| `QueryByEntity(Entity As Object)` | `Object` |  |
| `MeasureDistance(Element1 As Object, Element2 As Object, DistanceType As MeasureDistanceTypeConstants, [out] Distance As Double*, [out] DX As Double*, [out] DY As Double*, [out] DZ As Double*, [in,out] Point1 As SAFEARRAY(Double)*, [in,out] Point2 As SAFEARRAY(Double)*)` | `void` |  |
| `MeasureAngleEx(Element1 As Object, Element2 As Object, Element3 As Object, [out] Angle1 As Double*, [out] Angle2 As Double*, [out] Angle3 As Double*, [out] Angle4 As Double*)` | `void` |  |
| `InquireElement(Element As Object, InPoint As SAFEARRAY(Double)*, CoordinateSystem As Variant, [in,out] Point As SAFEARRAY(Double)*, [out] SurfaceArea As Double*, [out] Volume As Double*, [out] Length As Double*)` | `void` |  |
| `Get3dPrintInfo([out] iNumberOfTriangles As Int*, [out] iNumberOfPoints As Int*, [out] iNumberOfEdges As Int*, [out] dMeshSurfaceArea As Double*, [out] dMeshVolume As Double*, [out] dFileSize As Double*, [out] dExportToleranceValue As Double*, [out] dSurfacePlaneAngTol As Double*, [Type As Print3DFileType])` | `void` | Returns Geometry Information of 3D print document |
