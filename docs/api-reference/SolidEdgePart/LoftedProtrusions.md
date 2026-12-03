<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / LoftedProtrusions

## LoftedProtrusions

*dispinterface* · `{7AA82DDB-486F-11D0-9D28-0800365D0602}`

A collection of LoftedProtrusion objects.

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
| `Item(index As Variant)` | [LoftedProtrusion*](LoftedProtrusion.md) | The items in a collection. |
| `AddSimple(NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, MaterialSide As FeaturePropertyConstants, StartTangentType As FeaturePropertyConstants, EndTangentType As FeaturePropertyConstants, [NumGuideCurves As Variant], [GuideCurves As Variant])` | [LoftedProtrusion*](LoftedProtrusion.md) | Adds a LoftedCutout or LoftedProtrusion object. |
| `Add(NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, SegmentMaps As Variant, MaterialSide As FeaturePropertyConstants, StartExtentType As FeaturePropertyConstants, StartExtentDistance As Double, StartSurfaceOrRefPlane As Object, EndExtentType As FeaturePropertyConstants, EndExtentDistance As Double, EndSurfaceOrRefPlane As Object, StartTangentType As FeaturePropertyConstants, StartTangentMagnitude As Double, EndTangentType As FeaturePropertyConstants, EndTangentMagnitude As Double, [NumGuideCurves As Variant], [GuideCurves As Variant])` | [LoftedProtrusion*](LoftedProtrusion.md) | Adds an occurrence of the referenced object. |
| `AddWithThinWall(NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, SegmentMaps As Variant, MaterialSide As FeaturePropertyConstants, StartExtentType As FeaturePropertyConstants, StartExtentDistance As Double, StartSurfaceOrRefPlane As Object, EndExtentType As FeaturePropertyConstants, EndExtentDistance As Double, EndSurfaceOrRefPlane As Object, StartTangentType As FeaturePropertyConstants, StartTangentMagnitude As Double, EndTangentType As FeaturePropertyConstants, EndTangentMagnitude As Double, ThinWall As Boolean, AddEndCaps As Boolean, RemoveInsideMaterial As Boolean, Thickness As Double, ThicknessSide As FeaturePropertyConstants, [NumGuideCurves As Variant], [GuideCurves As Variant])` | [LoftedProtrusion*](LoftedProtrusion.md) |  |
