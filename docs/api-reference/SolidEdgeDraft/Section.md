<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / Section

## Section

*dispinterface* · `{2F364920-5EB1-11CE-956A-08003601DFE5}`

A partition in a document that contains a list of sheets that belong to the partition.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name` *(hidden)* | `String` | read/write | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Sheets` | [SectionSheets*](SectionSheets.md) | read-only | Returns a collection of sheets that belong to the referenced object. |
| `Type` | [SheetSectionTypeConstants](enums.md#sheetsectiontypeconstants) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Activate()` | `void` | Makes the referenced object the active one. |
| `Move([InsertBefore As Variant], [InsertAfter As Variant])` *(hidden)* | `void` | Moves the referenced object. |
| `Deactivate()` | `void` | Deactivates the section. |
