<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / OffsetSurfaces

## OffsetSurfaces

*dispinterface* · `{D0CB6FA0-90EA-11D1-A24E-0800362BDC02}`

Represents a collection of OffsetSurface objects.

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
| `Item(index As Variant)` | [OffsetSurface*](OffsetSurface.md) | The items in a collection. |
| `Add(Side As FeaturePropertyConstants, offsetDistance As Double, FaceSet As Object, [Boundary As Variant])` | [OffsetSurface*](OffsetSurface.md) | Adds an occurrence of the referenced object. |
