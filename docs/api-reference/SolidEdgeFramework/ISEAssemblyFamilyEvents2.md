<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAssemblyFamilyEvents2

## ISEAssemblyFamilyEvents2

*interface* · `{ABA30234-04A4-47D7-86E4-E7FA1F162909}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeforeMemberActivate(theDocument As Object, memberName As String)` | `void` |  |
| `AfterMemberActivate(theDocument As Object, memberName As String)` | `void` |  |
| `BeforeMemberCreate(theDocument As Object, memberName As String)` | `void` |  |
| `AfterMemberCreate(theDocument As Object, memberName As String)` | `void` |  |
| `BeforeMemberDelete(theDocument As Object, memberName As String)` | `void` |  |
| `AfterMemberDelete(theDocument As Object, memberName As String)` | `void` |  |
| `BeforeMemberRename(theDocument As Object, OldMemberName As String)` | `void` | Fired before an alternate assembly member is renamed. |
| `AfterMemberRename(theDocument As Object, NewMemberName As String)` | `void` | Fired after an alternate assembly member is renamed. |
