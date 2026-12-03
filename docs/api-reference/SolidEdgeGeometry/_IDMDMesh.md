<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDMesh

## _IDMDMesh

*interface* · hidden · `{3552A7F5-A011-41E2-A93F-151CE756DB49}`

Represents the mesh surface geometry to provide access to information about the faces of a solid.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetTrianglePoints([out] FacetCount As Long*, [in,out] Points As SAFEARRAY(Double)*)` | `void` | Returns the number of facets and points for each facet for a face on facet body. |
| `GetTriangleNormals([out] FacetCount As Long*, [in,out] Normals As SAFEARRAY(Double)*)` | `void` | Returns the number of facets and normal for each facet for a face on facet body. |
| `GetTriangleData([out] FacetCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [in,out] Normals As SAFEARRAY(Double)*)` | `void` | Returns the number of facets and points and normal for each facet for a face on facet body. |
