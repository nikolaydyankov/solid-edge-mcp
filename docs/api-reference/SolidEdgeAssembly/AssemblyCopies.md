<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyCopies

## AssemblyCopies

*dispinterface* · `{CEAFF9A2-30FC-4B1E-B993-819724D0BAE3}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Count` | `Long` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `CountEx` | `Long` | read-only | get the count of opened assembly copies in both assembly and mirror assembly components |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AssemblyCopy*](AssemblyCopy.md) |  |
| `ItemEx(Index As Variant)` *(hidden)* | [AssemblyCopy*](AssemblyCopy.md) |  |
| `Add(FileName As String, SpecifiedComponentSelection As AssemblyCopyComponentConstants, [MirrorPlane As Variant], [IncludeAF As Variant], [AddNewComponentsOnUpdate As Variant], [NumSpecifiedComponents As Variant], [SpecifiedComponents As Variant], [CoordinateSystem As Variant])` | [AssemblyCopy*](AssemblyCopy.md) |  |
