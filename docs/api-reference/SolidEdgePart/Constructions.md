<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Constructions

## Constructions

*dispinterface* · `{C42C9A10-90F2-11D1-A24E-0800362BDC02}`

Represents a collection of Construction objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `ExtrudedSurfaces` | [ExtrudedSurfaces*](ExtrudedSurfaces.md) | read-only | Returns the ExtrudedSurfaces collection object. |
| `RevolvedSurfaces` | [RevolvedSurfaces*](RevolvedSurfaces.md) | read-only | Returns the RevolvedSurfaces collection object. |
| `OffsetSurfaces` | [OffsetSurfaces*](OffsetSurfaces.md) | read-only | Returns the OffsetSurfaces collection object. |
| `IntersectionCurves` | [IntersectionCurves*](IntersectionCurves.md) | read-only | Returns the IntersectionCurves collection object. |
| `CopyConstructions` | [CopyConstructions*](CopyConstructions.md) | read-only | Returns the CopyConstructions collection object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `IntersectionPoints` | [IntersectionPoints*](IntersectionPoints.md) | read-only | Returns the IntersectionPoints collection object. |
| `ProjectCurves` | [ProjectCurves*](ProjectCurves.md) | read-only | Returns the ProjectCurves collection object. |
| `LoftedSurfaces` | [LoftedSurfaces*](LoftedSurfaces.md) | read-only | Returns the LoftedSurfaces collection object. |
| `SweptSurfaces` | [SweptSurfaces*](SweptSurfaces.md) | read-only | Returns the SweptSurfaces collection object. |
| `KeyPointCurves` | [KeyPointCurves*](KeyPointCurves.md) | read-only | Returns the KeypointCurves object associated with the referenced Constructions object. |
| `ContourCurves` | [ContourCurves*](ContourCurves.md) | read-only | Returns the ContourCurves object associated with the referenced Constructions object. |
| `InterpartConstructions` | [InterpartConstructions*](InterpartConstructions.md) | read-only | Returns the InterpartConstruction collection object. |
| `StitchSurfaces` | [StitchSurfaces*](StitchSurfaces.md) | read-only | Returns the StitchSurfaces collection object. |
| `CurvesByTables` | [CurvesByTables*](CurvesByTables.md) | read-only | Returns the CurvesByTables collection. |
| `CopySurfaces` | [CopySurfaces*](CopySurfaces.md) | read-only | Returns the CopySurfaces collection object. |
| `DerivedCurves` | [DerivedCurves*](DerivedCurves.md) | read-only | Returns the DerivedCurves collection. |
| `SurfaceByBoundaries` | [SurfaceByBoundaries*](SurfaceByBoundaries.md) | read-only | Retunrs the SurfaceByBoundaries collection. |
| `MirrorCopyGeometries` | [MirrorCopyGeometries*](MirrorCopyGeometries.md) | read-only |  |
| `CrossCurves` | [CrossCurves*](CrossCurves.md) | read-only | Returns the CrossCurves collection. |
| `BlueSurfs` | [BlueSurfs*](BlueSurfs.md) | read-only | Returns the BlueSurfs collection. |
| `PartingSurfaces` | [PartingSurfaces*](PartingSurfaces.md) | read-only | Returns the PartingSurfaces collection. |
| `MidSurfaces` | [MidSurfaces*](MidSurfaces.md) | read-only | Returns the MidSurfaces collection object. |
| `BSplineSurfaces` | [BSplineSurfaces*](BSplineSurfaces.md) | read-only | Returns the BSpline Surface collection object. |
| `PatternCopyGeometries` | [PatternCopyGeometries*](PatternCopyGeometries.md) | read-only | Returns the PatternCopyGeometries collection object. |
| `WrapSketchs` | [WrapSketchs*](WrapSketchs.md) | read-only |  |
| `UnitedBodies` | [UnitedBodies*](UnitedBodies.md) | read-only |  |
| `RecoveredBodies` | [RecoveredBodies*](RecoveredBodies.md) | read-only |  |
| `ToggleToConstructions` | [ToggleToConstructions*](ToggleToConstructions.md) | read-only |  |
| `IsoclineCurves` | [IsoclineCurves*](IsoclineCurves.md) | read-only |  |
| `RuledSurfaces` | [RuledSurfaces*](RuledSurfaces.md) | read-only |  |
| `Sketch3DFeatures` | [Sketch3DFeatures*](Sketch3DFeatures.md) | read-only |  |
| `HelicalCurves` | [HelicalCurves*](HelicalCurves.md) | read-only |  |
| `ConvertToMeshes` | [ConvertToMeshes*](ConvertToMeshes.md) | read-only | Collection of conversions of Construction Bodies to Mesh |
| `SubdivisionFeatures` | [SubdivisionFeatures*](SubdivisionFeatures.md) | read-only | Collection of Subdivision Feature |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [ConstructionModel*](ConstructionModel.md) | The items in a collection. |
