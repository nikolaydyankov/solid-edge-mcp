<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldBeadByRevolvedProtrusions

## WeldBeadByRevolvedProtrusions

*dispinterface* · `{BE148282-6194-11D4-BB37-00C04F79BEA5}`

Represents a collection of WeldBeadByRevolvedProtrusion objects.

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
| `Item(index As Variant)` | [WeldBeadByRevolvedProtrusion*](WeldBeadByRevolvedProtrusion.md) | The items in a collection. |
| `AddFinite(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, [ProfilePlaneSide As Variant], [AngleofRevolution As Variant])` | [WeldBeadByRevolvedProtrusion*](WeldBeadByRevolvedProtrusion.md) | Adds a multi-profile 3-D feature object to an object collection. |
| `AddFiniteByKeyPoint(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, [ProfilePlaneSide As Variant])` | [WeldBeadByRevolvedProtrusion*](WeldBeadByRevolvedProtrusion.md) | Adds or removes material from a multi-profile feature starting at a specified surface and extending to a specified key point. |
