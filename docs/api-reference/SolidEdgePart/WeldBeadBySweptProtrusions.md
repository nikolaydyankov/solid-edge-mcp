<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldBeadBySweptProtrusions

## WeldBeadBySweptProtrusions

*dispinterface* · `{CEFEAF77-5F3B-11D4-BB36-00C04F79BEA5}`

Represents a collection of WeldBeadSweptProtrusion objects.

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
| `Item(index As Variant)` | [WeldBeadBySweptProtrusion*](WeldBeadBySweptProtrusion.md) | The items in a collection. |
| `Add(NumCurves As Long, TraceCurves As Variant, TraceCurveTypes As Variant, NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, SegmentMaps As Variant, MaterialSide As FeaturePropertyConstants, StartExtentType As FeaturePropertyConstants, StartExtentDistance As Double, StartSurfaceOrRefPlane As Object, EndExtentType As FeaturePropertyConstants, EndExtentDistance As Double, EndSurfaceOrRefPlane As Object)` | [WeldBeadBySweptProtrusions*](WeldBeadBySweptProtrusions.md) | Adds an occurrence of the referenced object. |
