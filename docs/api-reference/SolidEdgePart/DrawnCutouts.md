<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / DrawnCutouts

## DrawnCutouts

*dispinterface* · `{F56260F1-A46C-11D2-99C1-080036947803}`

A collection of DrawnCutout objects.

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
| `Item(index As Variant)` | [DrawnCutout*](DrawnCutout.md) | The items in a collection. |
| `Add(Profile As Object, Depth As Double, ProfileSide As DrawnCutoutFeatureConstants, DepthSide As DrawnCutoutFeatureConstants, MaterialSide As DrawnCutoutFeatureConstants, [DieRadius As Variant], [TaperAngle As Variant], [ProfileCornerRadius As Variant], [RoundEdges As Variant], [RoundCorners As Variant])` | [DrawnCutout*](DrawnCutout.md) | Adds an occurrence of the referenced object. |
| `AddEx(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, Depth As Double, ProfileSide As DrawnCutoutFeatureConstants, DepthSide As DrawnCutoutFeatureConstants, MaterialSide As DrawnCutoutFeatureConstants, [DieRadius As Variant], [TaperAngle As Variant], [ProfileCornerRadius As Variant], [RoundEdges As Variant], [RoundCorners As Variant])` | [DrawnCutout*](DrawnCutout.md) | Adds an occurrence of the referenced object. |
