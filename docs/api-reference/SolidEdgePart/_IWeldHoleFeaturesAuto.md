<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / _IWeldHoleFeaturesAuto

## _IWeldHoleFeaturesAuto

*interface* · hidden · `{DDD759F4-5D84-11D4-A451-0004AC968F18}`

Represents a collection of WeldHole objects.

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
| `Item(index As Variant)` | [WeldHole](WeldHole.md) | The items in a collection. |
| `AddFinite(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, FiniteDepth As Double, Data As HoleData*)` | [WeldHole](WeldHole.md) | Adds a 3-D feature object to an object collection. |
| `AddFromTo(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, FromFaceOrRefPlane As Object, ToFaceOrRefPlane As Object, Data As HoleData*)` | [WeldHole](WeldHole.md) | Adds or removes material from a feature between specified surfaces or reference planes. |
| `AddThroughAll(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, Data As HoleData*)` | [WeldHole](WeldHole.md) | Adds or removes material from a feature starting at a specified surface and extending through all surfaces in the feature. |
| `AddFiniteByKeyPoint(NumberOfParts As Long, PartArray As SAFEARRAY(Model*)*, NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, Data As HoleData*)` | [WeldHole](WeldHole.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
