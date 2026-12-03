<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldBeadByExtrudedProtrusions

## WeldBeadByExtrudedProtrusions

*dispinterface* · `{0D29CEC4-835F-11D4-BB50-00C04F79BEA5}`

Represents a collection of WeldBeadProtrusion objects.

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
| `Item(index As Variant)` | [WeldBeadByExtrudedProtrusion*](WeldBeadByExtrudedProtrusion.md) | The items in a collection. |
| `AddFinite(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, Depth As Double)` | [WeldBeadByExtrudedProtrusion*](WeldBeadByExtrudedProtrusion.md) | Adds a 3-D feature object to an object collection. |
| `AddFromTo(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, FromFaceOrRefPlane As Object, ToFaceOrRefPlane As Object)` | [WeldBeadByExtrudedProtrusion*](WeldBeadByExtrudedProtrusion.md) | Adds or removes material from a feature between specified surfaces or reference planes. |
| `AddFiniteByKeyPoint(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*)` | [WeldBeadByExtrudedProtrusion*](WeldBeadByExtrudedProtrusion.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
