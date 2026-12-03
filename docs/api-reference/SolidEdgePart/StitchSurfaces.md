<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / StitchSurfaces

## StitchSurfaces

*dispinterface* · `{0299709F-C61A-4D7B-95A5-64969F9C600F}`

Represents a collection of StitchSurface objects.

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
| `Item(index As Variant)` | [StitchSurface*](StitchSurface.md) | The items in a collection. |
| `Add(NumberOfSurfaces As Long, SurfaceArray As SAFEARRAY(Object)*, [Heal As Variant], [Tolerance As Variant])` | [StitchSurface*](StitchSurface.md) | Adds an occurrence of the referenced object. |
| `AddByMultiple(NumberOfSurfaces As Long, SurfaceArray As SAFEARRAY(Object)*, [out] NumberOfStitchFeatures As Long*, [in,out] StitchFeatures As SAFEARRAY(Object)*, [Heal As Variant], [Tolerance As Variant])` | `void` |  |
