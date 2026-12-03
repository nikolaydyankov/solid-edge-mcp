<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ModelLinks

## ModelLinks

*dispinterface* · `{A32FC155-10C7-11D0-A1C3-08003627CF02}`

Represents a collection of ModelLink objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [ModelLink*](ModelLink.md) | The items in a collection. |
| `Add(FileName As String)` | [ModelLink*](ModelLink.md) | Adds an occurrence of the referenced object. |
| `ReduceFile()` *(hidden)* | `void` | Reduces the file size of the associated DraftDocument object by eliminating any unused links to Parts or Assemblies. |
