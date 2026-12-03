<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartingSurfaces

## PartingSurfaces

*dispinterface* · `{C6DD4343-7123-4E63-A697-A877AE13AEFB}`

A collection of PartingSurface objects.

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
| `Item(index As Variant)` | [PartingSurface*](PartingSurface.md) | The items in a collection. |
| `Add(NumberOfEdges As Long, EdgeArray As SAFEARRAY(Object)*, pReferencePlane As Object, Distance As Double, SideType As FeaturePropertyConstants)` | [PartingSurface*](PartingSurface.md) | A collection of PartingSurface objects. |
