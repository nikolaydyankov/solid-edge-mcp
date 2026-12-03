<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RedefineFaces

## RedefineFaces

*dispinterface* · `{59D47016-C933-475A-BDB7-A8D34BC2A51A}`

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
| `Item(index As Variant)` | [RedefineFace*](RedefineFace.md) | The items in a collection. |
| `Add(NumberOfFaces As Long, [in,out] FacesArray As SAFEARRAY(Object)*, NumberOfEdgesAndTypes As Long, [in,out] NonLaminarEdgesArray As SAFEARRAY(Object)*, [in,out] TangencyTypeArray As SAFEARRAY(RedefineFaceTangencyType)*, FaceMerge As SurfaceByBoundaryPatchTopology, ReplaceFacesOnSolidBody As Boolean)` | [RedefineFace*](RedefineFace.md) |  |
