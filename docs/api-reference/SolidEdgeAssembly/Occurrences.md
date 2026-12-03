<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Occurrences

## Occurrences

*dispinterface* · `{7AD88CC9-E2F4-11D2-BED3-080036B4D502}`

A collection of occurrence objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | A member of the ObjectType constant set. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Occurrence*](Occurrence.md) | The items in a collection. |
| `AddByFilename(OccurrenceFileName As String, [UseSimplifiedPart As Variant])` | [Occurrence*](Occurrence.md) | Adds an occurrence to the active assembly. |
| `AddWithTransform(OccurrenceFileName As String, OriginX As Double, OriginY As Double, OriginZ As Double, AngleX As Double, AngleY As Double, AngleZ As Double)` | [Occurrence*](Occurrence.md) | Adds an occurrence to the active assembly using a transformed coordinate system. |
| `AddWithMatrix(OccurrenceFileName As String, Matrix As SAFEARRAY(Double)*)` | [Occurrence*](Occurrence.md) | Adds an occurrence to the active assembly using a transformation matrix. |
| `AddTube(TubeSegments As SAFEARRAY(Object)*, PartFileName As String*, [TemplateFileName As Variant], [IsSolid As Variant], [Material As Variant], [BendRadius As Variant], [OuterDiameter As Variant], [MinimumFlatLength As Variant], [WallThickness As Variant], [ExtendStart As Variant], [ExtendEnd As Variant], [AddConnectRelations As Variant], [StartEndTreatmentType As Variant], [StartEndTreatmentInsideDiameter As Variant], [StartEndTreatmentOutsideDiameter As Variant], [StartEndTreatmentRadius As Variant], [StartEndTreatmentDepth As Variant], [StartEndTreatmentAngle As Variant], [EndEndTreatmentType As Variant], [EndEndTreatmentInsideDiameter As Variant], [EndEndTreatmentOutsideDiameter As Variant], [EndEndTreatmentRadius As Variant], [EndEndTreatmentDepth As Variant], [EndEndTreatmentAngle As Variant])` | [Occurrence*](Occurrence.md) | Creates a new Occurrence object in the Assembly document. This occurrence behaves like any other occurrence in the Assembly file, except it successfully returns a Tube object when the Tube property is invoked on the Occurrence. |
| `AddTubeBIDM(TubeSegments As SAFEARRAY(Object)*, FilePath As String, DocumentNumber As String, RevisionID As String, Title As String, [out] NewFileName As String*, [TemplateFileName As Variant], [IsSolid As Variant], [Material As Variant], [BendRadius As Variant], [OuterDiameter As Variant], [MinimumFlatLength As Variant], [WallThickness As Variant], [ExtendStart As Variant], [ExtendEnd As Variant], [AddConnectRelations As Variant], [StartEndTreatmentType As Variant], [StartEndTreatmentInsideDiameter As Variant], [StartEndTreatmentOutsideDiameter As Variant], [StartEndTreatmentRadius As Variant], [StartEndTreatmentDepth As Variant], [StartEndTreatmentAngle As Variant], [EndEndTreatmentType As Variant], [EndEndTreatmentInsideDiameter As Variant], [EndEndTreatmentOutsideDiameter As Variant], [EndEndTreatmentRadius As Variant], [EndEndTreatmentDepth As Variant], [EndEndTreatmentAngle As Variant])` | [Occurrence*](Occurrence.md) | Creates a new Occurrence object in the Assembly document. This occurrence behaves like any other occurrence in the Assembly file, except it successfully returns a Tube object when the Tube property is invoked on the Occurrence. |
| `AddFamilyByFilename(OccurrenceFileName As String, MemberName As String)` | [Occurrence*](Occurrence.md) | Adds a family occurrence by filename. |
| `AddFamilyWithTransform(OccurrenceFileName As String, OriginX As Double, OriginY As Double, OriginZ As Double, AngleX As Double, AngleY As Double, AngleZ As Double, MemberName As String)` | [Occurrence*](Occurrence.md) | Adds a family occurrence with a transformed coordinate axis system. |
| `AddFamilyWithMatrix(OccurrenceFileName As String, Matrix As SAFEARRAY(Double)*, MemberName As String)` | [Occurrence*](Occurrence.md) | Adds a family occurrence with matrix to the referenced Occurrences collection object. |
| `AddByTemplate(OccurrenceFileName As String, [TemplateFileName As Variant])` | [Occurrence*](Occurrence.md) | Adds an occurrence using a specified template. |
| `ReorderOccurrence(OccurrenceToReorder As Object, TargetOccurrence As Object, AfterTarget As Boolean)` | `void` | Reorders an occurrence before or after the specified occurrence. |
| `AddAsAdjustablePart(OccurrenceFileName As String)` | [Occurrence*](Occurrence.md) | Adds the part as adjustable. |
| `GetOccurrence(ID As Long)` | [Occurrence*](Occurrence.md) | Gets an occurrence with the specified identifier. |
