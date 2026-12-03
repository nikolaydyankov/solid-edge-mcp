<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Tube

## Tube

*dispinterface* · `{56A41246-9B92-11D3-8FD4-00C04FA15548}`

An object that encapsulates all tube-related information (for example, Tube path, material, bend radii, and wall thickness) in the associated Occurrence object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `PartFileName` | `String` | read-only | Returns the fully qualified path name of the Part file associated with the referenced Tube object. |
| `InsideArea` | `Double` | read-only | Returns the area in square meters (expressed as a Double) of the inside area of the referenced Tube object. |
| `InsideVolume` | `Double` | read-only | Returns the volume in cubic meters (expressed as a Double) of the inside volume of the referenced Tube object. |
| `IsSolid` | `Boolean` | read/write | Returns True if the referenced object encloses a finite, well-defined, volume. |
| `DefaultBendRadius` | `Double` | read/write | Sets and returns the default bend radius for the referenced Tube object. |
| `UsesGlobalBendRadius` | `Boolean` | read/write | Specifies whether or not the referenced Tube object uses the global bend radius for the associated AssemblyDocument. |
| `UsesGlobalOuterDiameter` | `Boolean` | read/write | Specifies whether or not the referenced Tube object uses the global outer diameter for the associated AssemblyDocument. |
| `UsesGlobalMinimumFlatLength` | `Boolean` | read/write | Specifies whether or not the referenced Tube object uses the global minimum flat length for the associated AssemblyDocument. |
| `UsesGlobalWallThickness` | `Boolean` | read/write | Specifies whether or not the referenced Tube object uses the wall thickness for the associated AssemblyDocument. |
| `MinimumFlatLength` | `Double` | read/write | Sets and returns the minimum allowable length of a straight tube for the referenced Tube object. |
| `WallThickness` | `Double` | read/write | Specifies a wall thickness to be applied to the referenced Tube object. |
| `OuterDiameter` | `Double` | read/write | Sets and returns the outer diameter of the referenced Tube object. |
| `Material` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | read/write | Sets and returns the material (expressed as an existing FaceStyle object) of the referenced Tube object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `ExtentStart` | `Double` | read/write | Specifies the tube extent start. |
| `ExtentEnd` | `Double` | read/write | Specifies the tube extent end. |
| `TubeMaterial` | `String` | read/write | Sets and returns the material (expressed as an existing FaceStyle object) of the referenced Tube object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Path([out] NumElementsInPath As Long*, [[out] Path As Variant*], [[out] Reversed As Variant*])` | `void` | Returns the directory path name of the referenced object. |
| `AddSegment(TubeSegment As Object, [out] Status As TubeSegmentAdditionStatusConstants*)` | `void` | Adds a segment to a Tube path. |
| `RemoveSegment(TubeSegment As Object, [out] Status As TubeSegmentRemovalStatusConstants*)` | `void` | Removes a segment from the referenced Tube object. |
| `IsBendRadiusOverridden(Segment1 As Object, Segment2 As Object, [out] IsOverridden As Boolean*)` | `void` | Specifies whether or not the bend radius between two specified segments uses the global bend radius (returns False) or has been defined for that instance (returns True). |
| `GetBendRadius(Segment1 As Object, Segment2 As Object, [out] BendRadius As Double*)` | `void` | Returns the bend radius between two specified segements for the referenced Tube object. |
| `SetBendRadius(Segment1 As Object, Segment2 As Object, BendRadius As Double)` | `void` | Specifies the radius of the bend between two intersecting Segment objects. |
| `BendTable([[out] CutLength As Variant*], [[out] NumOfBends As Variant*], [[out] FeedLength As Variant*], [[out] RotationAngle As Variant*], [[out] BendRadius As Variant*], [ReverseBendOrder As Variant*], [SaveToFileName As Variant], [[out] BendAngle As Variant*])` | `void` | Returns the bend table settings for the referenced Tube object. |
| `GetEndTreatment(StartOrEnd As Boolean, [[out] EndTreatmentType As Variant*], [[out] InsideDiameter As Variant*], [[out] OutsideDiameter As Variant*], [[out] Depth As Variant*], [[out] Radius As Variant*], [[out] Angle As Variant*])` | `void` | Returns end treatment information for the referenced Tube object. |
| `SetEndTreatment(StartOrEnd As Boolean, [EndTreatmentType As Variant], [InsideDiameter As Variant], [OutsideDiameter As Variant], [Depth As Variant], [Radius As Variant], [Angle As Variant])` | `void` | Sets end treatment information for the referenced Tube object. |
| `GetTubePropertyNameAndValueByPid(TubePropertyPid As TubePropertyPidConstants, [out] TubePropertyName As String*, [out] TubePropertyValue As String*)` | `void` | Retrieves the localized name and formated value for the tube property specified by the pid. |
| `UpdateTubeFileProperties()` | `void` | Populates the new tube properties into an existing tube file for reports and parts lists. |
| `GetPathSegmentsRelations([out] NumSegmentRelations As Long*, [[out] SegmentRelations As Variant*])` | `void` |  |
| `IsFrozen([out] bFrozen As Boolean*)` | `void` |  |
| `IsLinked([out] bLinked As Boolean*)` | `void` |  |
| `Freeze()` | `void` |  |
| `Thaw()` | `void` |  |
| `BreakLink()` | `void` |  |
