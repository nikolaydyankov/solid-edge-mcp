<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDVertex

## _IDMDVertex

*interface* · hidden · `{09FCA07C-DFBF-11D0-A275-080036C5ED02}`

Holds the topological position of the endpoint of an Edge.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Edges` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `UpdatesCounter` | `Long` | read-only | Returns the number of times the referenced object has been modified. |
| `ID` | `Int` | read-only | Returns the Parasolid ID of the Vertex. |
| `Tag` | `Int` | read-only | Returns the Parasolid Tag of the Vertex. |
| `Body` | `Object` | read-only | Returns the Body of the Vertex. |
| `Loops` | `Object` | read-only | Returns the Loops that are bounded by the current Vertex. |
| `Shells` | `Object` | read-only | Returns the shells that are bounded by the current Vertex. |
| `Document` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetPointData([in,out] Point As SAFEARRAY(Double)*)` | `void` | Returns the point data for the referenced object. |
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
