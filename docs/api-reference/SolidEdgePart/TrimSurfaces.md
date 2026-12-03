<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / TrimSurfaces

## TrimSurfaces

*dispinterface* · `{6E909C4B-9919-4111-ABE8-2647F4733570}`

Represents a collection of TrimSurface objects.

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
| `Item(index As Variant)` | [TrimSurface*](TrimSurface.md) | The items in a collection. |
| `Add(NumberOfTools As Long, ToolsArray As SAFEARRAY(Object)*, AreaSide As TrimSurfaceAreaSideConstants)` | [TrimSurface*](TrimSurface.md) | Adds an occurrence of the referenced object. |
| `AddByPointOnFace(NumberOfCordinates As Long, PointOnFaceArray As SAFEARRAY(Double)*, NumberOfDirectionCordinates As Long, DirectionArray As SAFEARRAY(Double)*, NumberOfTargets As Long, TargetArray As SAFEARRAY(Object)*, NumberOfTools As Long, ToolArray As SAFEARRAY(Object)*)` | [TrimSurface*](TrimSurface.md) | Adds an occurrence of the referenced object. |
