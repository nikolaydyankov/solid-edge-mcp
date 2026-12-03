<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / StructuralFrames

## StructuralFrames

*dispinterface* · `{D38D0CC0-92D3-46FE-A3F0-27831CD78946}`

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
| `Item(Index As Variant)` | [StructuralFrame*](StructuralFrame.md) | The items in a collection. |
| `Add(PartFileName As String, NumPaths As Long, Path As SAFEARRAY(Object)*, [GlobalEndConditions As Variant], [GlobalEndConditionValue As Variant], [AutoPosition As Variant])` | [StructuralFrame*](StructuralFrame.md) | Adds an occurrence of the referenced object. |
| `AddByOrientation(PartFileName As String, CoOrdinateSystemName As String, NumPaths As Long, Path As SAFEARRAY(Object)*, [PreferredOrientationPlane As Variant], [GlobalEndConditions As Variant], [GlobalEndConditionValue As Variant], [AutoPosition As Variant])` | [StructuralFrame*](StructuralFrame.md) | Adds an occurrence of the referenced object using input orientation. |
| `Delete(StructuralFrame As StructuralFrame*)` | `void` | Deletes the referenced object. |
| `FrameSaveAs(FileName As String)` | `void` |  |
| `FrameSaveAsTranslated(FileName As String)` | `void` |  |
| `FrameSaveAsBiDM(FilePath As String, DocumentNumber As String, Revision As String, Title As String)` | `String` |  |
| `GetStructuralFrameByOccurrence(Occurrence As Object)` | [StructuralFrame*](StructuralFrame.md) | Getting the StructuralFrame object by occurrence.This will be helpful when getting structural frame for patterned or mirrored components. |
| `AddWithSplitOnIntersection(PartFileName As String, NumPaths As Long, Path As SAFEARRAY(Object)*, [PreferredOrientationPlane As Variant], [GlobalEndConditions As Variant], [GlobalEndConditionValue As Variant], [AutoPosition As Variant], [CoOrdinateSystemName As String])` | [StructuralFrame*](StructuralFrame.md) | Creates frame with split option enabled |
