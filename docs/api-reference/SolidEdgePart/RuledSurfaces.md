<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RuledSurfaces

## RuledSurfaces

*dispinterface* · hidden · `{748E155B-4889-44C7-90B3-F0E66D787E19}`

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
| `Item(index As Variant)` | [RuledSurface*](RuledSurface.md) | Get the constraints object from Isocline Curves |
| `Add(NumberofEntities As Long, pEdgesForRuledSurface As SAFEARRAY(Object)*, pPlaneOrAxis As Object, dRulMagnitude As Double, dRulAngle As Double, eRulType As RuledSurfaceTypeConstants, eRulDirection As RuledSurfaceDirectionConstants, eRulSide As RuledSurfaceSideConstants)` | `Object` | Add Ruled Surface |
