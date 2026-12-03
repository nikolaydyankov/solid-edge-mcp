<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SweptProtrusions

## SweptProtrusions

*dispinterface* · `{1C388960-46AC-11D0-93F3-08003601E202}`

A collection of SweptProtrusion objects.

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
| `Item(index As Variant)` | [SweptProtrusion*](SweptProtrusion.md) | The items in a collection. |
| `Add(NumCurves As Long, TraceCurves As Variant, TraceCurveTypes As Variant, NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, SegmentMaps As Variant, MaterialSide As FeaturePropertyConstants, StartExtentType As FeaturePropertyConstants, StartExtentDistance As Double, StartSurfaceOrRefPlane As Object, EndExtentType As FeaturePropertyConstants, EndExtentDistance As Double, EndSurfaceOrRefPlane As Object)` | [SweptProtrusion*](SweptProtrusion.md) | Adds an occurrence of the referenced object. |
| `AddWithThinWall(NumCurves As Long, TraceCurves As Variant, TraceCurveTypes As Variant, NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, SegmentMaps As Variant, MaterialSide As FeaturePropertyConstants, StartExtentType As FeaturePropertyConstants, StartExtentDistance As Double, StartSurfaceOrRefPlane As Object, EndExtentType As FeaturePropertyConstants, EndExtentDistance As Double, EndSurfaceOrRefPlane As Object, ThinWall As Boolean, AddEndCaps As Boolean, RemoveInsideMaterial As Boolean, Thickness As Double, ThicknessSide As FeaturePropertyConstants)` | [SweptProtrusion*](SweptProtrusion.md) |  |
