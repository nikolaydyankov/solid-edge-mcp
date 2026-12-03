<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / _IWeldRevolvedCutoutFeaturesAuto

## _IWeldRevolvedCutoutFeaturesAuto

*interface* · hidden · `{C33AD04A-695C-11D4-A431-0004AC96A939}`

Represents a collection fo WeldRevolvedCutout objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [WeldRevolvedCutout](WeldRevolvedCutout.md) | The items in a collection. |
| `AddFinite(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, Profile As Profile*, RefAxis As RefAxis*, ProfileSide As FeaturePropertyConstants, [ProfilePlaneSide As Variant], [AngleofRevolution As Variant])` | [WeldRevolvedCutout](WeldRevolvedCutout.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteByKeyPoint(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, Profile As Profile*, RefAxis As RefAxis*, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, ProfileSide As FeaturePropertyConstants, [ProfilePlaneSide As Variant])` | [WeldRevolvedCutout](WeldRevolvedCutout.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
| `AddFiniteMulti(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, [ProfilePlaneSide As Variant], [AngleofRevolution As Variant])` | [WeldRevolvedCutout](WeldRevolvedCutout.md) | Adds a multi-profile 3-D feature object to an object collection. |
| `AddFiniteByKeyPointMulti(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, [ProfilePlaneSide As Variant])` | [WeldRevolvedCutout](WeldRevolvedCutout.md) | Adds or removes material from a multi-profile feature starting at a specified surface and extending to a specified key point. |
