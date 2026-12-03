<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MatchFlangeFaces

## MatchFlangeFaces

*dispinterface* · `{0CB33E5D-AD35-4B45-A658-64AB6D96A6E1}`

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
| `Item(index As Variant)` | [MatchFlangeFace*](MatchFlangeFace.md) |  |
| `Add(FlangeFace As Object, TargetPlane As Object, [OffsetSide As Variant], [offsetDistance As Variant])` | [MatchFlangeFace*](MatchFlangeFace.md) |  |
