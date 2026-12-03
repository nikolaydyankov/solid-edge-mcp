<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDVertices

## _IDMDVertices

*interface* · hidden · `{09FCA06D-DFBF-11D0-A275-080036C5ED02}`

Represents a collection of Vertices.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `IsUserDefined` | `Boolean` | read-only | Specifies whether or not the referenced collection has had edges or faces manually added to it. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | `Object` | The items in a collection. |
| `Add(Item As Object)` | `void` | Adds an occurrence of the referenced object. |
| `Remove(Item As Object)` | `void` | Removes a specified object from the referenced collection. |
| `RemoveAll()` | `void` | Removes all objects from the referenced object. |
