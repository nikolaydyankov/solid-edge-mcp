<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAddInSaveAsTranslator

## ISEAddInSaveAsTranslator

*interface* · `{687193BC-5302-443A-B267-96F54D355DB6}`

An interface that allows an add-in to add save as capability for Solid Edge files.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `AddInSaveAsTranslatorEvents` | [AddInSaveAsTranslatorEvents](AddInSaveAsTranslatorEvents.md) | read-only | An object that provides the connection point for save as events notifications |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetSaveAsTranlatorInfo(DocumentType As DocumentTypeConstants, Filter As String)` | `void` | Adds Save As data to be used in the file save as user interface for a specific document type. |
