<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / EmbossFeatures

## EmbossFeatures

*dispinterface* · `{9C40AE05-21EA-488C-BEB2-DEB95F3CFE1F}`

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
| `Item(index As Variant)` | [EmbossFeature*](EmbossFeature.md) | The items in a collection. |
| `Add(pTargetBody As Object, NumberOfTools As Long, ToolsArray As SAFEARRAY(Object)*, ThickenOn As Boolean, DefaultSide As Boolean, dClearance As Double, dThickness As Double, [DieRoundOption As FeaturePropertyConstants], [PunchCornerRoundOption As FeaturePropertyConstants], [dDieSideRadius As Double], [dPunchSideRadius As Double])` | [EmbossFeature*](EmbossFeature.md) | Adds an occurrence of the referenced object. |
