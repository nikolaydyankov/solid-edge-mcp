<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ReliefPatchFeatures

## ReliefPatchFeatures

*dispinterface* · `{CACB3F19-0C71-3319-86C5-0F9CBF527443}`

Collection of Relief Patch Features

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
| `Item(index As Variant)` | [ReliefPatchFeature*](ReliefPatchFeature.md) |  |
| `Add(nNumEntitiesInArray As Long, EdgesOrprofilesArray As SAFEARRAY(Object)*)` | [ReliefPatchFeature*](ReliefPatchFeature.md) | Add a Relief patch Feature |
| `AddAll()` | [ReliefPatchFeature*](ReliefPatchFeature.md) | Adds all possible Relief Patch Feature |
