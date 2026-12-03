<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / TopologyReference

## TopologyReference

*dispinterface* · `{6C7BD538-A2B0-11D3-8049-00C04FA15287}`

Represents an object that references a topological object (an edge or a face, for example).

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Object` | `Object` | read-only | Returns the dispatch interface associated with the site. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetMatrix([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the transformation matrix for the referenced Occurrence or Reference object. This matrix defines the current position and orientation of the object. |
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
| `GetOccurrencesInPath([out] TopOccurrence As Object*, [out] NumSubOccurrencesInPath As Long*, [out] NumBoundSubOccurrencesInPath As Long*, [in,out] BoundSubOccurrencesInPath As SAFEARRAY(Object)*)` | `void` |  |
