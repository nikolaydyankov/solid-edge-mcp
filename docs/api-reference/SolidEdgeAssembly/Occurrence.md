<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Occurrence

## Occurrence

*dispinterface* · `{600251C5-E2F4-11D2-BED3-080036B4D502}`

An instance of an Occurrence or subassembly within an assembly.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `PartFileName` *(hidden)* | `String` | read-only |  |
| `PartDocument` *(hidden)* | `Object` | read-only |  |
| `ReferenceOnly` | `Boolean` | read/write | Returns the 'reference-only' state of the active occurrence. |
| `Subassembly` | `Boolean` | read-only | Returns True if the referenced object is a subassembly. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | A member of the ObjectType constant set. |
| `Quantity` | `Long` | read/write | Returns the number of occurrences of the referenced object. |
| `Visible` | `Boolean` | read/write | Controls the display of the referenced object. |
| `Locatable` | `Boolean` | read/write | Sets and returns the referenced object's locatable state. |
| `Status` | [OccurrenceStatusConstants](enums.md#occurrencestatusconstants) | read-only | Returns the status (a member of the OccurrenceStatusConstants constant set) of the referenced Occurrence. |
| `Relations3d` | `Object` | read-only | Returns a collection of Relations3d objects for the referenced Part. |
| `IncludeInBom` | `Boolean` | read/write | Controls whether or not the referenced occurrence is included in reports. |
| `DisplayInDrawings` | `Boolean` | read/write | Controls whether or not the referenced occurrence or assembly is visible in the draft environment. |
| `DisplayInSubAssembly` | `Boolean` | read/write | Specifies whether the referenced occurrence is shown or hidden when this assembly is inserted into another assembly. |
| `IncludeInPhysicalProperties` | `Boolean` | read/write | Controls whether or not the referenced occurrence is included in physical property calculations. |
| `IsForeign` | `Boolean` | read-only | Specifies whether or not the referenced occurrence orginated from an application other than Solid Edge. |
| `Style` | `String` | read/write | Returns the style for the referenced object. |
| `FaceStyle` | `Object` | read/write | Sets and returns the FaceStyle object for the referenced occurrence. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `OccurrenceFileName` | `String` | read-only | Returns the name of the data file for the OccurrenceDocument object of the active occurrence. |
| `OccurrenceDocument` | `Object` | read-only | Returns the OccurrenceDocument object for the active occurrence. |
| `Activate` | `Boolean` | read/write | Makes the referenced object the active one. |
| `TopLevelDocument` | [AssemblyDocument*](AssemblyDocument.md) | read-only | Returns the toplevel AssemblyDocument object. |
| `SubOccurrences` | [SubOccurrences*](SubOccurrences.md) | read-only | Returns the Suboccurrences collection object for the referenced Occurrence. |
| `NongraphicQuantity` | `Double` | read/write | Gets or sets the non-graphic quantity numeric value if one exists. |
| `IsNongraphic` | `Boolean` | read-only | Returns True if the referenced Occurrence is non-graphic, false if it is not. |
| `HasNongraphicQuantity` | `Boolean` | read-only | Returns True if the referenced Occurrence has a non-graphic quantity numeric value, false if it does not. |
| `NongraphicPrecision` | `Long` | read-only | Returns the number of digits of precision to use to display the non-graphic quantity numeric value if one exists. |
| `NongraphicDescription` | `String` | read-only | Returns the non-graphic quantity description if one exists. |
| `IsFamilyOfAssembly` | `Boolean` | read-only |  |
| `UseSimplified` | `Boolean` | read/write | Gets or sets whether the referenced leafpart Occurrence is using a simplified model. |
| `DisplayReferencePlanes` | `Boolean` | read/write | Specifies whether reference planes are visible in the referenced object. |
| `DisplayCoordinateSystems` | `Boolean` | read/write | Specifies whether coordinate systems are visible in the referenced object. |
| `DisplayConstructions` | `Boolean` | read/write | Specifies whether constructions are visible in the referenced object. |
| `DisplayConstrCurves` | `Boolean` | read/write | Specifies whether construction curves are visible in the referenced object. |
| `DisplayReferenceAxes` | `Boolean` | read/write | Specifies whether reference axes are visible in the referenced object. |
| `DisplaySketches` | `Boolean` | read/write | Specifies whether sketches are visible in the referenced object. |
| `DisplayAsLastSaved` | `Boolean` | read/write | Specifies whether the last saved display is visible in the referenced object. |
| `Adjustable` | `Boolean` | read/write | Specifies whether the referenced object is adjustable. |
| `IsAdjustablePart` | `Boolean` | read-only | Tests whether part is adjustable part. |
| `HasBodyOverride` | `Boolean` | read-only |  |
| `Body` | `Object` | read-only |  |
| `IsPatterned` | `Boolean` | read-only |  |
| `IsPatternItem` | `Boolean` | read-only |  |
| `IncludeInInterference` | `Boolean` | read/write |  |
| `DisplayAsReference` | `Boolean` | read/write |  |
| `SubassemblyBodies` | [SubassemblyBodies*](SubassemblyBodies.md) | read-only |  |
| `ItemNumber` | `Int` | read/write |  |
| `ReferencePlanesVisible` | `Boolean` | read/write |  |
| `CoordinateSystemsVisible` | `Boolean` | read/write |  |
| `SketchesVisible` | `Boolean` | read/write |  |
| `HasUserDefinedName` | `Boolean` | read-only |  |
| `IsStructuralFrameItem` | `Boolean` | read-only |  |
| `IsWire` | `Boolean` | read-only |  |
| `IsPipeFitting` | `Boolean` | read-only |  |
| `IsPipeSegment` | `Boolean` | read-only |  |
| `IsFastenerSystemItem` | `Boolean` | read-only |  |
| `DisplayCenterline` | `Boolean` | read/write |  |
| `NodeType` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only |  |
| `IsCopy` | `Boolean` | read-only |  |
| `IsFamilyOfParts` | `Boolean` | read-only | Returns if the occurence is a family of parts i.e a member or a master |
| `DisplayLiveSections` | `Boolean` | read/write |  |
| `DisplayDimensions` | `Boolean` | read/write |  |
| `DisplayAnnotations` | `Boolean` | read/write |  |
| `DisplayDesignBody` | `Boolean` | read/write |  |
| `CustomPropertyValue(CustomPropertyName As String)` | `String` | read/write |  |
| `OccurrenceID` | `Long` | read-only | Returns an identifier for the occurrence. |
| `IsInternalComponent` | `Boolean` | read-only | Returns True if the referenced object is an internal component. |
| `InternalComponent` | [InternalComponent*](InternalComponent.md) | read-only | Returns the referenced object if it is an internal component. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select(Replace As Boolean)` | `void` | Selects the referenced object in the active window. |
| `PutTransform(OriginX As Double, OriginY As Double, OriginZ As Double, AngleX As Double, AngleY As Double, AngleZ As Double)` | `void` | Sets the current location and orientation of the referenced object. |
| `GetTransform([out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*, [out] AngleX As Double*, [out] AngleY As Double*, [out] AngleZ As Double*)` | `void` | Returns the current location and orientation of the referenced object. |
| `PutOrigin(OriginX As Double, OriginY As Double, OriginZ As Double)` | `void` | Sets a new origin for the referenced object. |
| `GetOrigin([out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*)` | `void` | Returns the origin for the referenced object. |
| `Move(DeltaX As Double, DeltaY As Double, DeltaZ As Double)` | `void` | Moves the referenced object. |
| `Rotate(AxisX1 As Double, AxisY1 As Double, AxisZ1 As Double, AxisX2 As Double, AxisY2 As Double, AxisZ2 As Double, Angle As Double)` | `void` | Rotates the referenced object. |
| `PutMatrix(Matrix As SAFEARRAY(Double)*, Replace As Boolean)` | `void` | Sets the transformation matrix for the referenced occurrence. |
| `GetMatrix([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the transformation matrix for the referenced occurrence. |
| `Replace(NewOccurrenceFileName As String, ReplaceAll As Boolean, [NewFamilyMemberName As Variant])` | `void` | Replaces the referenced file with a new file. |
| `Mirror(pPlane As Object)` *(hidden)* | `void` | Mirror the referenced occurrence. |
| `MakeWritable()` | `void` | Sets the referenced Occurrence or subassembly to allow changes to be written to the file. |
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
| `CreateTopologyReference(ReferenceKey As SAFEARRAY(Byte)*, [out] TopologyReference As TopologyReference**)` | `void` | Creates a TopologyReference object that points to a topological (G&T) element contained within the definition of the referenced Occurrence or SubOccurrence object. |
| `IsTube()` | `Boolean` | Returns True if the referenced Occurrence is a Tube, false if it is not. |
| `GetTube()` | [Tube*](Tube.md) |  |
| `SwapFamilyMember(MemberName As String, SwapAllOccurrences As Boolean)` | `void` | Swaps the current family member with one you specify. |
| `GetFaceStyle2(vbHonourPrefs As Boolean)` | `Object` |  |
| `MakeAdjustablePart()` | [AdjustablePart*](AdjustablePart.md) | Makes the part as adjustable. Part file must be adjustable. |
| `GetAdjustablePart()` | [AdjustablePart*](AdjustablePart.md) | Returns the adjustable part object. |
| `IsAlternateComponent()` | `Boolean` |  |
| `AddAlternateComponent(AlternateComponentFileName As String)` | `void` |  |
| `RemoveAlternateComponent(AlternateComponentFileName As String)` | `void` |  |
| `RemoveAllAlternateComponents()` | `void` |  |
| `GetAllAlternateComponents([out] AlternateComponentCount As Long*, [out] AlternateComponentFileNames As SAFEARRAY(String)*)` | `void` |  |
| `GetSimplifiedBodies([out] NumBodies As Long*, [in,out] SimplifiedBodies As SAFEARRAY(Object)*)` | `void` |  |
| `CaptureRelationships(RelationshipCount As Long, RelationshipsToCapture As SAFEARRAY(Object)*)` | `void` |  |
| `ClearCapturedRelationships()` | `void` |  |
| `GetBodyInversionMatrix([in,out] InvMatrix As SAFEARRAY(Double)*)` | `void` |  |
| `GetExplodeMatrix([in,out] Matrix As SAFEARRAY(Double)*)` | `void` |  |
| `RemoveOverrideBody()` | `void` |  |
| `GetRangeBox([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` *(hidden)* | `void` |  |
| `RetrieveHoleLocation()` | `void` | Retrieves the construction surfaces representing the hole locations from the cross section component file. These surfaces can be used to create holes as per the standard at appropriate locations in the frames. |
| `DeleteHoleLocation()` | `void` | Deletes the construction surfaces from the frame. |
| `GetInterpartDrivingOccurrences([out] NumDrivingOccurrences As Long*, [in,out] DrivingOccurrences As SAFEARRAY(Object)*)` | `void` |  |
| `GetInterpartDrivenOccurrences([out] NumDrivenOccurrences As Long*, [in,out] DrivenOccurrences As SAFEARRAY(Object)*)` | `void` |  |
| `CreateTopologyReferenceToBodyOverride(ReferenceKey As SAFEARRAY(Byte)*, [out] TopologyReference As TopologyReference**)` | `void` |  |
| `ResetName()` | `void` |  |
| `Range([out] x_min As Double*, [out] y_min As Double*, [out] z_min As Double*, [out] x_max As Double*, [out] y_max As Double*, [out] z_max As Double*)` | `void` |  |
| `GetSimplifiedBodies2([out] NumBodies As Long*, [in,out] SimplifiedBodies As SAFEARRAY(Object)*, [in,out] Transforms As SAFEARRAY(Variant)*)` | `void` | Returns an array of bodies and an array of transforms for those bodies contained in the simplified assembly model of the occurrence. |
| `FileMissing()` | `Boolean` | Returns a bool value if the file is missing or not |
| `RecheckMissingFile()` | `Boolean` | Returns a bool value if the file is found which was previously missing |
| `FrameSaveAs(FileName As String)` | `void` |  |
| `FrameSaveAsTranslated(FileName As String)` | `void` |  |
| `PutStyleUsePartStyle()` | `void` |  |
| `PutStyleNone()` | `void` |  |
| `GetStyleNone()` | `Boolean` |  |
| `GetStyleUsePartStyle()` | `Boolean` |  |
| `FrameSaveAsBiDM(FilePath As String, DocumentNumber As String, Revision As String, Title As String)` | `String` |  |
| `BindKeyToTopology(BodyOverride As Boolean, ReferenceKey As SAFEARRAY(Byte)*)` | `Object` | Binds to topology object for given key |
| `GetSectionedFacetData(PartID As Long, [out] FacetDataPresence As OccurrenceSectionedFacetDataConstants*, [out] FacetCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [in,out] Normals As SAFEARRAY(Double)*, [in,out] TextureCoords As SAFEARRAY(Double)*, [in,out] StyleIDs As SAFEARRAY(Long)*, [in,out] FaceIDs As SAFEARRAY(Long)*)` | `void` | Returns the facet information for the sectioned graphics against the referenced object. |
| `CutLength([out] dCutLength As Double*)` | `void` | Returns CutLength of the occurrence ; if it is StructuralFrame item. |
| `MiterCut([out] MiterCut1 As Double*, [out] MiterCut2 As Double*)` | `void` | Returns MiterCut of the occurrence; if it is StructuralFrame item. |
| `SideFaceEndAngle([out] SideFaceEndAngle1 As Double*, [out] SideFaceEndAngle2 As Double*)` | `void` | Returns SideFaceEnd Angle value of occurence if it is StructuralFrame item |
| `EndFaceEndAngle([out] EndFaceEndAngle1 As Double*, [out] EndFaceEndAngle2 As Double*)` | `void` | Returns EndFaceEndAngle value of occurence if it is StructuralFrame item |
| `ApplyFaceStyleOverride(ObjectToApplyFaceStyleOverride As Object, eStyleContantType As AssemblyFaceStyleOverrideConstants, bstrStyleName As String, ReplaceExistingStyles As Boolean)` | `void` |  |
| `GetFaceStyleOverride(ObjectToGetFaceStyleOverride As Object, [out] peStyleContantType As AssemblyFaceStyleOverrideConstants*, [out] plStyleID As Long*)` | `void` |  |
| `GetNameEx(vbHonourDocumentNameFormula As Boolean)` | `String` | Returns the name of the occurrence, with an option to honour Document Name Formula |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
| `GetUsedPartConfigurations([out] NumConfigurations As Long*, [in,out] PartConfigurations As SAFEARRAY(String)*)` | `void` | Returns the part configurations used by this occurrence |
| `SetUsedPartConfigurations(NumConfigurations As Long, PartConfigurations As SAFEARRAY(String)*)` | `void` | Sets the part configurations used by this occurrence |
| `ClearUsedPartConfigurations()` | `void` | Clears the part configurations used by this occurrence |
