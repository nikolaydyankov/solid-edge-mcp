<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Paths

## Paths

*dispinterface* · `{3823602A-1748-4108-A76B-6E3F8C6FFD68}`

Collection of keypoint curve objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only | The items in a collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Path*](Path.md) | The items in a collection. |
| `Add(NumPoints As Long, PointTypeConstants As SAFEARRAY(PointTypeConstants)*, EdgeSet As SAFEARRAY(Object)*, KeyPointTypeConstants As SAFEARRAY(KeyPointType)*, Array As SAFEARRAY(Double)*, StartpointEndType As KeypointEndConditionConstants, [EndpointEndType As Variant])` | [Path*](Path.md) | Adds an occurrence of the referenced object. |
