<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / LoftedSurfaces

## LoftedSurfaces

*dispinterface* · `{557EEDE3-CA15-11D2-9791-080036EDE102}`

Represents a collection of LoftedSurface objects.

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
| `Item(index As Variant)` | [LoftedSurface*](LoftedSurface.md) | The items in a collection. |
| `Add(NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, StartExtentType As FeaturePropertyConstants, EndExtentType As FeaturePropertyConstants, StartTangentType As FeaturePropertyConstants, StartTangentMagnitude As Double, EndTangentType As FeaturePropertyConstants, EndTangentMagnitude As Double, [NumGuideCurves As Variant], [GuideCurves As Variant], [WantEndCaps As Boolean])` | [LoftedSurface*](LoftedSurface.md) | Adds an occurrence of the referenced object. |
| `Add2(NumSections As Long, CrossSections As Variant, CrossSectionTypes As Variant, Origins As Variant, StartExtentType As FeaturePropertyConstants, EndExtentType As FeaturePropertyConstants, StartTangentType As FeaturePropertyConstants, StartTangentMagnitude As Double, EndTangentType As FeaturePropertyConstants, EndTangentMagnitude As Double, [NumGuideCurves As Variant], [GuideCurves As Variant], [WantEndCaps As Boolean], [OutputSurfaceType As FeaturePropertyConstants])` | [LoftedSurface*](LoftedSurface.md) | Adds an occurrence of the referenced object. |
