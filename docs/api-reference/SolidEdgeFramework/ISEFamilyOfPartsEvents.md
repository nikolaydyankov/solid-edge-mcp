<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEFamilyOfPartsEvents

## ISEFamilyOfPartsEvents

*interface* · `{A054F88B-9C75-11D3-A3F0-0004AC969A5D}`

Represents a collection of Family of Parts events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AfterMemberDocumentCreated(theMember As Object)` | `void` | Occurs when a new family of parts file is created. |
| `AfterMemberDocumentRenamed(theMember As Object, OldName As String)` | `void` | Occurs when a user executes the Rename command on a family of parts file. |
| `BeforeMemberDocumentDeleted(theMember As Object)` | `void` | Occurs when a specified family of parts member is deleted from a part document. |
