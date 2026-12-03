<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MirrorCopyGeometries

## MirrorCopyGeometries

*dispinterface* · `{CD85AF35-EDC3-4C17-91A5-99D6FDE3AA41}`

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
| `Item(index As Variant)` | [MirrorCopyGeometry*](MirrorCopyGeometry.md) | The items in a collection. |
| `Add(NumberofEntities As Long, EntityArray As SAFEARRAY(Object)*, MirrorPlane As Object)` | [MirrorCopyGeometry*](MirrorCopyGeometry.md) | Adds an occurrence of the referenced object. |
| `AddByRemoveOriginal(NumberofEntities As Long, EntityArray As SAFEARRAY(Object)*, MirrorPlane As Object, RemoveOriginal As Boolean)` | [MirrorCopyGeometry*](MirrorCopyGeometry.md) | Adds an occurrence of the referenced object. |
