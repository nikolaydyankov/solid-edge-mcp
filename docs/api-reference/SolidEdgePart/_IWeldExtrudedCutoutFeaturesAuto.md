<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / _IWeldExtrudedCutoutFeaturesAuto

## _IWeldExtrudedCutoutFeaturesAuto

*interface* · hidden · `{72AF5CBD-2A8D-11D4-A422-0004AC96A939}`

Represents a collection of WeldExtrudedCutout objects.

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
| `Item(index As Variant)` | [WeldExtrudedCutout](WeldExtrudedCutout.md) | The items in a collection. |
| `AddFinite(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, Profile As Profile*, ProfileSide As FeaturePropertyConstants, ProfilePlaneSide As FeaturePropertyConstants, Depth As Double)` | [WeldExtrudedCutout](WeldExtrudedCutout.md) | Adds a 3-D feature object to an object collection. |
| `AddFromTo(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, Profile As Profile*, ProfileSide As FeaturePropertyConstants, FromFaceOrRefPlane As Object, ToFaceOrRefPlane As Object)` | [WeldExtrudedCutout](WeldExtrudedCutout.md) | Adds or removes material from a feature between specified surfaces or reference planes. |
| `AddThroughAll(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, Profile As Profile*, ProfileSide As FeaturePropertyConstants, ProfilePlaneSide As FeaturePropertyConstants)` | [WeldExtrudedCutout](WeldExtrudedCutout.md) | Adds or removes material from a feature starting at a specified surface and extending through all surfaces in the feature. |
| `AddFiniteByKeyPoint(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, Profile As Profile*, ProfileSide As FeaturePropertyConstants, ProfilePlaneSide As FeaturePropertyConstants, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*)` | [WeldExtrudedCutout](WeldExtrudedCutout.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
| `AddFiniteMulti(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, Depth As Double)` | [WeldExtrudedCutout](WeldExtrudedCutout.md) | Adds a multi-profile 3-D feature object to an object collection. |
| `AddFromToMulti(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, FromFaceOrRefPlane As Object, ToFaceOrRefPlane As Object)` | [WeldExtrudedCutout](WeldExtrudedCutout.md) | Adds or removes material from a multi-profile feature between specified surfaces or reference planes. |
| `AddThroughAllMulti(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants)` | [WeldExtrudedCutout](WeldExtrudedCutout.md) | Adds or removes material from a feature starting at a specified surface and extending through all surfaces in the feature. |
| `AddFiniteByKeyPointMulti(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*)` | [WeldExtrudedCutout](WeldExtrudedCutout.md) | Adds or removes material from a multi-profile feature starting at a specified surface and extending to a specified key point. |
