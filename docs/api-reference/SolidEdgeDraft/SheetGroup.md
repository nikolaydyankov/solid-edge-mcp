<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / SheetGroup

## SheetGroup

*dispinterface* · `{741593AE-A753-49AE-8C92-99315D899A80}`

A group of working sheets.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `Key` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Sheets` | [SheetGroupSheets*](SheetGroupSheets.md) | read-only | Returns a collection of sheets that belong to the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the sheet group and all of the sheets within it. |
