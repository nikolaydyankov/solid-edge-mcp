<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DraftProfile

## DraftProfile

*dispinterface* · `{2189B19A-4A41-42BA-B3E0-73E89D481399}`

Draft Profile Object

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Lines2d` | [Lines2d*](../SolidEdgeFrameworkSupport/Lines2d.md) | read-only | Returns the Lines2d collection object for the referenced object. |
| `Circles2d` | [Circles2d*](../SolidEdgeFrameworkSupport/Circles2d.md) | read-only | Returns the Circles2d collection object for the referenced object. |
| `Arcs2d` | [Arcs2d*](../SolidEdgeFrameworkSupport/Arcs2d.md) | read-only | Returns the Arcs2d collection object for the referenced object. |
| `Ellipses2d` | [Ellipses2d*](../SolidEdgeFrameworkSupport/Ellipses2d.md) | read-only | Returns the Ellipses2d collection object for the referenced object. |
| `BsplineCurves2d` | [BSplineCurves2d*](../SolidEdgeFrameworkSupport/BSplineCurves2d.md) | read-only | Returns the BSplineCurves2d collection object for the referenced object. |
| `EllipticalArcs2d` | [EllipticalArcs2d*](../SolidEdgeFrameworkSupport/EllipticalArcs2d.md) | read-only | Returns the EllipticalArcs2d collection object for the referenced object. |
| `Dimensions` | [Dimensions*](../SolidEdgeFrameworkSupport/Dimensions.md) | read-only | Returns the Dimensions collection object for the referenced object. |
| `Relations2d` | [Relations2d*](../SolidEdgeFrameworkSupport/Relations2d.md) | read-only | Returns the Relations2d collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Validate()` | [ProfileValidationStatus](enums.md#profilevalidationstatus) | Validates the profile geometry depending on the parent, e.g. single open profile, close profile, lines arcs only, etc. |
| `BeginEdit()` | `void` | Call this method before editing the profile, and EndEdit after complete. |
| `EndEdit()` | `void` | Call this method after calling BeginEdit and Validate, when profile edits are complete. |
