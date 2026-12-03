<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ConvertToMeshes

## ConvertToMeshes

*dispinterface* · `{A05243E9-6A02-4C3B-B669-F179DB61482E}`

Collection of conversions to Mesh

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
| `Item(index As Variant)` | [ConvertToMesh*](ConvertToMesh.md) | The items in a collection. |
| `Add(Body As Object)` | [ConvertToMesh*](ConvertToMesh.md) | Adds an occurrence of the referenced object. |
