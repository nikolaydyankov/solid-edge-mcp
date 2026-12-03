<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / SubOccurrence

## SubOccurrence

*dispinterface* · `{C32A477B-8C85-11D3-9737-0060973828B5}`

An instance of an SubOccurrence or subassembly within an assembly.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `TopLevelDocument` | [AssemblyDocument*](AssemblyDocument.md) | read-only | Returns the toplevel AssemblyDocument object. |
| `SubOccurrenceDocument` | `Object` | read-only | Returns the suboccurrence document object. |
| `SubOccurrenceFileName` | `String` | read-only | Returns the suboccurrence file name. |
| `SubOccurrences` | [SubOccurrences*](SubOccurrences.md) | read-only | Returns the SubOccurrences collection object that enumerates the next level sub-occurrence objects. |
| `Subassembly` | `Boolean` | read-only | Returns True if the referenced object is a subassembly. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | A member of the ObjectType constant set. |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `Visible` | `Boolean` | read/write | Controls the display of the sub-occurrence |
| `UseSimplified` | `Boolean` | read/write | Returns True if the referenced object is using a simplified model. |
| `DisplayReferencePlanes` | `Boolean` | read/write | Specifies whether reference planes are visible in the referenced object. |
| `DisplayCoordinateSystems` | `Boolean` | read/write | Specifies whether coordinate systems are visible in the referenced object. |
| `DisplayConstructions` | `Boolean` | read/write | Specifies whether constructions are visible in the referenced object. |
| `DisplayConstrCurves` | `Boolean` | read/write | Specifies whether construction curves are visible in the referenced object. |
| `DisplayReferenceAxes` | `Boolean` | read/write | Specifies whether reference axes are visible in the referenced object. |
| `DisplaySketches` | `Boolean` | read/write | Specifies whether sketches are visible in the referenced object. |
| `DisplayAsLastSaved` | `Boolean` | read/write | Specifies whether the last saved display is visible in the referenced object. |
| `Adjustable` | `Boolean` | read/write | Specifies whether the referenced object is adjustable. |
| `ThisAsOccurrence` | [Occurrence*](Occurrence.md) | read-only |  |
| `HasBodyOverride` | `Boolean` | read-only |  |
| `Body` | `Object` | read-only |  |
| `IsPatterned` | `Boolean` | read-only |  |
| `IsPatternItem` | `Boolean` | read-only |  |
| `IsAdjustablePart` | `Boolean` | read-only |  |
| `SubassemblyBodies` | [SubassemblyBodies*](SubassemblyBodies.md) | read-only |  |
| `ItemNumber` | `Int` | read/write |  |
| `ReferencePlanesVisible` | `Boolean` | read/write |  |
| `CoordinateSystemsVisible` | `Boolean` | read/write |  |
| `SketchesVisible` | `Boolean` | read/write |  |
| `DisplayCenterline` | `Boolean` | read/write |  |
| `Reference` | [Reference*](../SolidEdgeFramework/Reference.md) | read-only |  |
| `NodeType` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only |  |
| `DisplayLiveSections` | `Boolean` | read/write |  |
| `DisplayDimensions` | `Boolean` | read/write |  |
| `DisplayAnnotations` | `Boolean` | read/write |  |
| `DisplayDesignBody` | `Boolean` | read/write |  |
| `HideInDrawing` | `Boolean` | read/write |  |
| `HideInSubassembly` | `Boolean` | read/write |  |
| `Locatable` | `Boolean` | read/write |  |
| `DisplayAsDraftReference` | `Boolean` | read/write |  |
| `ExcludeFromPhysicalProperties` | `Boolean` | read/write |  |
| `ExcludeFromReports` | `Boolean` | read/write |  |
| `ExcludeFromInterference` | `Boolean` | read/write |  |
| `CustomPropertyValue(CustomPropertyName As String)` | `String` | read/write |  |
| `FaceStyle` | `Object` | read/write |  |
| `Style` | `String` | read/write |  |
| `IsInternalComponent` | `Boolean` | read-only | Returns True if the referenced object is an internal component. |
| `InternalComponent` | [InternalComponent*](InternalComponent.md) | read-only | Returns the referenced object if it is an internal component. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
| `GetMatrix([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the transformation matrix for the referenced suboccurrence. |
| `CreateTopologyReference(ReferenceKey As SAFEARRAY(Byte)*, [out] TopologyReference As TopologyReference**)` | `void` | Creates a TopologyReference object that points to a topological (G&T) element contained within the definition of the referenced Occurrence or SubOccurrence object. |
| `GetMaterial([in,out] DiffuseColor As SAFEARRAY(Double)*, [in,out] AmbientColor As SAFEARRAY(Double)*, [in,out] SpecularColor As SAFEARRAY(Double)*, [in,out] EmissionColor As SAFEARRAY(Double)*, [out] Shininess As Double*, [out] Opacity As Double*)` | `void` | Returns the material conditions for the referenced SubOccurrence object. |
| `PutMatrix(Matrix As SAFEARRAY(Double)*, Replace As Boolean)` | `void` |  |
| `GetSimplifiedBodies([out] NumBodies As Long*, [in,out] SimplifiedBodies As SAFEARRAY(Object)*)` | `void` |  |
| `GetBodyInversionMatrix([in,out] InvMatrix As SAFEARRAY(Double)*)` | `void` |  |
| `MakeAdjustablePart()` | [AdjustablePart*](AdjustablePart.md) |  |
| `GetAdjustablePart()` | [AdjustablePart*](AdjustablePart.md) |  |
| `GetExplodeMatrix([in,out] Matrix As SAFEARRAY(Double)*)` | `void` |  |
| `RemoveOverrideBody()` | `void` |  |
| `GetRangeBox([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` *(hidden)* | `void` |  |
| `GetInterpartDrivingOccurrences([out] NumDrivingOccurrences As Long*, [in,out] DrivingOccurrences As SAFEARRAY(Object)*)` | `void` |  |
| `GetInterpartDrivenOccurrences([out] NumDrivenOccurrences As Long*, [in,out] DrivenOccurrences As SAFEARRAY(Object)*)` | `void` |  |
| `CreateTopologyReferenceToBodyOverride(ReferenceKey As SAFEARRAY(Byte)*, [out] TopologyReference As TopologyReference**)` | `void` |  |
| `Range([out] x_min As Double*, [out] y_min As Double*, [out] z_min As Double*, [out] x_max As Double*, [out] y_max As Double*, [out] z_max As Double*)` | `void` |  |
| `FileMissing()` | `Boolean` | Returns a bool value stating the file is missing or not |
| `RecheckMissingFile()` | `Boolean` | Returns a bool value if the file is found which was previously missing |
| `GetFaceStyle2(vbHonourPrefs As Boolean)` | `Object` |  |
| `PutStyleUsePartStyle()` | `void` |  |
| `PutStyleNone()` | `void` |  |
| `GetStyleNone()` | `Boolean` |  |
| `GetStyleUsePartStyle()` | `Boolean` |  |
| `BindKeyToTopology(BodyOverride As Boolean, ReferenceKey As SAFEARRAY(Byte)*)` | `Object` | Binds to topology object for given key |
| `GetSectionedFacetData(PartID As Long, [out] FacetDataPresence As OccurrenceSectionedFacetDataConstants*, [out] FacetCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [in,out] Normals As SAFEARRAY(Double)*, [in,out] TextureCoords As SAFEARRAY(Double)*, [in,out] StyleIDs As SAFEARRAY(Long)*, [in,out] FaceIDs As SAFEARRAY(Long)*)` | `void` | Returns the facet information for the sectioned graphics against the referenced object. |
| `ApplyFaceStyleOverride(ObjectToApplyFaceStyleOverride As Object, eStyleContantType As AssemblyFaceStyleOverrideConstants, bstrStyleName As String, ReplaceExistingStyles As Boolean)` | `void` |  |
| `GetFaceStyleOverride(ObjectToGetFaceStyleOverride As Object, [out] peStyleContantType As AssemblyFaceStyleOverrideConstants*, [out] plStyleID As Long*)` | `void` |  |
| `GetNameEx(vbHonourDocumentNameFormula As Boolean)` | `String` | Returns the name of the occurrence, with an option to honour Document Name Formula |
| `GetUsedPartConfigurations([out] NumConfigurations As Long*, [in,out] PartConfigurations As SAFEARRAY(String)*)` | `void` | Returns the part configurations used by this occurrence |
| `SetUsedPartConfigurations(NumConfigurations As Long, PartConfigurations As SAFEARRAY(String)*)` | `void` | Sets the part configurations used by this occurrence |
| `ClearUsedPartConfigurations()` | `void` | Clears the part configurations used by this occurrence |
