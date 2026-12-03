<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / Sheets

## Sheets

*dispinterface* · `{9A318380-3398-11CE-956A-08003601DFE5}`

A collection of Sheet objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Get2DModelSheet` | [Sheet*](Sheet.md) | read-only | Returns the 2D Model Sheet. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Sheet*](Sheet.md) | The items in a collection. |
| `Add([Name As Variant], [SectionName As Variant], [InsertBefore As Variant], [InsertAfter As Variant])` *(hidden)* | [Sheet*](Sheet.md) | Adds an occurrence of the referenced object. |
| `AddSheet([Name As Variant], [SectionType As SheetSectionTypeConstants], [InsertBefore As Variant], [InsertAfter As Variant])` | [Sheet*](Sheet.md) | Adds a sheet to the referenced Sheets collection. |
| `Rename(OldName As String, NewName As String)` | `void` | Assigns a new name to the specified object. |
