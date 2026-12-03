<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEDividePartEvents

## ISEDividePartEvents

*interface* · `{03A58A85-9CFB-11D3-A3F0-0004AC969A5D}`

Represents a collection of DividedPart-based events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AfterDividePartDocumentCreated(theMember As Object)` | `void` | Occurs when Populate is called (and succeeds) for a Divided Part. |
| `AfterDividePartDocumentRenamed(theMember As Object, OldName As String)` | `void` | Occurs when the interactive Rename command is run on a DividedPart or when the DividedPart.DocumentName property changes. |
| `BeforeDividePartDocumentDeleted(theMember As Object)` | `void` | Occurs when a DividedPart object is deleted from the collection. |
