<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / NormalCutouts

## NormalCutouts

*dispinterface* · `{EFC43F90-6627-11D3-BF59-00C04F72E274}`

Represents a collection of NormalCutout objects.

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
| `Item(index As Variant)` | [NormalCutout*](NormalCutout.md) | The items in a collection. |
| `AddFiniteMulti(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, Depth As Double, Method As FeaturePropertyConstants)` | [NormalCutout*](NormalCutout.md) | Normal Cutout Finite method |
| `AddFromToMulti(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, FromFaceOrRefPlane As Object, ToFaceOrRefPlane As Object, Method As FeaturePropertyConstants)` | [NormalCutout*](NormalCutout.md) | Normal Cutout From/To method |
| `AddThroughNextMulti(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, Method As FeaturePropertyConstants)` | [NormalCutout*](NormalCutout.md) | Normal Cutout Through Next method |
| `AddThroughAllMulti(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, Method As FeaturePropertyConstants)` | [NormalCutout*](NormalCutout.md) | Normal Cutout Through All method |
| `AddFiniteByKeyPointMulti(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, Method As FeaturePropertyConstants)` | [NormalCutout*](NormalCutout.md) | Normal Cutout Finite By Keypoint method |
