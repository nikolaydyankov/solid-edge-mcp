<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CopySurfaces

## CopySurfaces

*dispinterface* · `{FA2F1064-6314-4FE5-80C1-F05C11C40040}`

Represents a collection of CopySurface objects.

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
| `Item(index As Variant)` | [CopySurface*](CopySurface.md) | The items in a collection. |
| `Add(NumberOfFaces As Long, FaceArray As SAFEARRAY(Object)*, [InternalBoundary As Variant], [ExternalBoundary As Variant])` | [CopySurface*](CopySurface.md) | Adds an occurrence of the referenced object. |
