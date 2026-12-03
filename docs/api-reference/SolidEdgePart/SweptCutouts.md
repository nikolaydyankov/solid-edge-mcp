<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SweptCutouts

## SweptCutouts

*dispinterface* · `{7469DCB0-46AC-11D0-93F3-08003601E202}`

A collection of SweptCutout objects.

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
| `Item(index As Variant)` | [SweptCutout*](SweptCutout.md) | The items in a collection. |
| `Add(NumCurves As Long, TraceCurves As Variant, TraceCurveTypes As Variant, NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, SegmentMaps As Variant, MaterialSide As FeaturePropertyConstants, StartExtentType As FeaturePropertyConstants, StartExtentDistance As Double, StartSurfaceOrRefPlane As Object, EndExtentType As FeaturePropertyConstants, EndExtentDistance As Double, EndSurfaceOrRefPlane As Object)` | [SweptCutout*](SweptCutout.md) | Adds an occurrence of the referenced object. |
| `AddMultiBody(NumCurves As Long, TraceCurves As Variant, TraceCurveTypes As Variant, NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, SegmentMaps As Variant, MaterialSide As FeaturePropertyConstants, StartExtentType As FeaturePropertyConstants, StartExtentDistance As Double, StartSurfaceOrRefPlane As Object, EndExtentType As FeaturePropertyConstants, EndExtentDistance As Double, EndSurfaceOrRefPlane As Object, NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | [SweptCutout*](SweptCutout.md) | Adds an occurrence of the referenced object. |
