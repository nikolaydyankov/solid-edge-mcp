<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WrapSketchs

## WrapSketchs

*dispinterface* · `{79A69A80-44A6-404E-81A3-D3D2F7B9748D}`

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
| `Item(index As Variant)` | [WrapSketch*](WrapSketch.md) |  |
| `Add(NumOfFaces As Long, FaceArray As SAFEARRAY(Object)*, NumofTools As Long, ToolArray As SAFEARRAY(Object)*)` | [WrapSketch*](WrapSketch.md) |  |
