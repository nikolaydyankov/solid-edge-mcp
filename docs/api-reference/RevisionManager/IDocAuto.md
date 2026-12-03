<!-- RevisionManager (RevMgr.tlb) -->
[RevisionManager](README.md) / IDocAuto

## IDocAuto

*dispinterface* · `{5CAC1972-0CD0-11D1-BC6F-0800360E1E02}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `LinkedDocuments([LinkTypeOption As Variant])` | `Object` | read-only |  |
| `Revision` | `String` |  |  |
| `DocNum` | `String` |  |  |
| `Parent` | `Object` |  |  |
| `Application` | `Object` |  |  |
| `FullName` | `String` |  |  |
| `_FullName` | `String` |  |  |
| `Status` | [DocumentStatus](../SolidEdgeFramework/enums.md#documentstatus) |  |  |
| `Occurrences` | `Int` |  |  |
| `AbsolutePath` | `String` |  |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Replace(NewFileName As String, [Options As Variant])` | `Long` |  |
| `Copy(NewFileName As String, [NewRevision As Variant], [NewDocNum As Variant], [Option As Variant])` | `Long` |  |
| `Rename(NewFileName As String, [NewRevision As Variant], [NewDocNum As Variant], [Option As Variant])` | `Long` |  |
| `Revise(NewFileName As String, [NewRevision As Variant], [NewDocNum As Variant])` | `Long` |  |
| `IsDocumentFOP([out] FOPStatus As Long*)` | `Long` |  |
| `SetPath(NewFileName As String)` | `Long` |  |
| `SaveAllLinks()` | `Long` |  |
| `OpenInSEEditor()` | `Long` |  |
| `GetMembersForFOA([out] Members As Variant*)` | `Long` |  |
| `GetOccurencesForMember(MemberName As String)` | `Int` |  |
| `IsAsmCopyChild([out] pACChild As Long*)` | `Long` |  |
| `Close()` | `void` |  |
| `SelectAll()` | `void` |  |
| `ExpandAll(bShowDuplicates As Boolean)` | `void` |  |
