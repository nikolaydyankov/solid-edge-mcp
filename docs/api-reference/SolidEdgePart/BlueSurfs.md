<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BlueSurfs

## BlueSurfs

*dispinterface* · `{71265122-9B7C-42A2-A480-0AF4A2609D32}`

A collection of BlueSurf objects.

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
| `Item(index As Variant)` | [BlueSurf*](BlueSurf.md) | The items in a collection. |
| `Add(NumSections As Long, CrossSections As SAFEARRAY(Object)*, Origins As SAFEARRAY(Object)*, SectionStartTangentType As FeaturePropertyConstants, SectionStartTangentMagnitude As Double, SectionEndTangentType As FeaturePropertyConstants, SectionEndTangentMagnitude As Double, NumGuideCurves As Long, GuideCurves As SAFEARRAY(Object)*, GuideStartTangentType As FeaturePropertyConstants, GuideStartTangentMagnitude As Double, GuideEndTangentType As FeaturePropertyConstants, GuideEndTangentMagnitude As Double, WantEndCaps As Boolean, Periodic As Boolean)` | [BlueSurf*](BlueSurf.md) | Adds an occurrence of the referenced object. |
