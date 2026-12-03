<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ExtendSurfaces

## ExtendSurfaces

*dispinterface* · `{3F923162-94AF-4493-9063-76930449EC7D}`

Represents a collection of ExtendSurface objects.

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
| `Item(index As Variant)` | [ExtendSurface*](ExtendSurface.md) | The items in a collection. |
| `Add(FaceDispatch As Object, NumberOfInputEdges As Long, EdgesArray As SAFEARRAY(Object)*, ExtensionDistance As Double, ExtensionType As ExtendSurfaceExtentTypeConstants)` | [ExtendSurface*](ExtendSurface.md) | Adds an occurrence of the referenced object. |
| `ValidEdge(EdgeDispatch As Object)` | `Boolean` | Determines whether the specified Edge object is valid input for the Add method for the referenced ExtendSurfaces object. |
| `AddEx(NumberOfInputEdges As Long, EdgesArray As SAFEARRAY(Object)*, ExtensionDistance As Double, ExtensionType As ExtendSurfaceExtentTypeConstants)` | [ExtendSurface*](ExtendSurface.md) |  |
| `Add1(NumberOfInputEdges As Long, EdgesArray As SAFEARRAY(Object)*, ExtensionDistance As Double, ExtensionType As ExtendSurfaceExtentTypeConstants, TargetSurface As Object)` | [ExtendSurface*](ExtendSurface.md) |  |
