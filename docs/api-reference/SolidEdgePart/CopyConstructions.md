<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CopyConstructions

## CopyConstructions

*dispinterface* · `{5C1D6360-90F0-11D1-A24E-0800362BDC02}`

Represents a collection of CopyConstruction objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [CopyConstruction*](CopyConstruction.md) | The items in a collection. |
| `Add(FileName As String, [XScale As Variant], [YScale As Variant], [ZScale As Variant], [MirrorPlane As Variant], [FamilyOfPartsMember As Variant], [CoordinateSystem As Variant], [IncludeDesignBody As Variant], [IncludeConstructionSolidBodies As Variant], [IncludeConstructionSurfaceBodies As Variant], [IncludeConstructionCurveBodies As Variant], [NumberOfIncludeBodies As Variant], [IncludeBodies As Variant], [CopyColors As Variant])` | [CopyConstruction*](CopyConstruction.md) | Adds an occurrence of the referenced object. |
| `AddBSplineCurveByPoles(numPoles As Long, Order As Long, Poles As SAFEARRAY(Double)*, Knots As SAFEARRAY(Double)*, [Weights As Variant])` | [CopyConstruction*](CopyConstruction.md) |  |
| `AddBodyByMeshFacets(NumberOfVertices As Long, VertextPostionsOfFacets As SAFEARRAY(Double)*)` | [CopyConstruction*](CopyConstruction.md) | Creates New Mesh Body from Mesh Facet Data |
| `AddBodyByTag(nBodyTag As Long)` | [CopyConstruction*](CopyConstruction.md) | Creates Copy Construction from Body Tag |
| `AddEx(FileName As String, [XScale As Variant], [YScale As Variant], [ZScale As Variant], [MirrorPlane As Variant], [FamilyOfPartsMember As Variant], [CoordinateSystem As Variant], [IncludeDesignBody As Variant], [IncludeConstructionSolidBodies As Variant], [IncludeConstructionSurfaceBodies As Variant], [IncludeConstructionCurveBodies As Variant], [NumberOfIncludeBodies As Variant], [IncludeBodies As Variant], [CopyColors As Variant], [ConfigName As String], [DeleteVoids As Variant])` | [CopyConstruction*](CopyConstruction.md) | Creates a CopiedPart constructions object by providing configuration and delete voids options. |
| `AddCopiedPartWithMatchedCoordinateSystems(FileName As String, [XScale As Variant], [YScale As Variant], [ZScale As Variant], [MirrorPlane As Variant], [FamilyOfPartsMember As Variant], [SourceCoordinateSystem As Variant], [TargetCoordinateSystem As Variant], [IncludeDesignBody As Variant], [IncludeConstructionSolidBodies As Variant], [IncludeConstructionSurfaceBodies As Variant], [IncludeConstructionCurveBodies As Variant], [NumberOfIncludeBodies As Variant], [IncludeBodies As Variant], [CopyColors As Variant], [ConfigName As String], [DeleteVoids As Variant])` | [CopyConstruction*](CopyConstruction.md) | Creates Part Copy feature with matched source and target document coordinate systems |
| `AddCopiedPartWithNonFeatureObjects(FileName As String, [XScale As Variant], [YScale As Variant], [ZScale As Variant], [MirrorPlane As Variant], [FamilyOfPartsMember As Variant], [SourceCoordinateSystem As Variant], [TargetCoordinateSystem As Variant], [IncludeDesignBody As Variant], [IncludeConstructionSolidBodies As Variant], [IncludeConstructionSurfaceBodies As Variant], [IncludeConstructionCurveBodies As Variant], [IncludeCoordinateSystems As Boolean], [IncludeReferencePlanes As Boolean], [IncludeSketches As Boolean], [NumberOfIncludeBodies As Variant], [IncludeBodies As Variant], [CopyColors As Variant], [ConfigName As String], [DeleteVoids As Variant])` | [CopyConstruction*](CopyConstruction.md) | Creates Part Copy feature with optional coordinate systems, reference planes, and sketches. |
