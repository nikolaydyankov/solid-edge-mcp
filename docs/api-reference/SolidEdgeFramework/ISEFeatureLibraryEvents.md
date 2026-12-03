<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEFeatureLibraryEvents

## ISEFeatureLibraryEvents

*interface* · `{EBF71669-ACF0-11D3-A3F3-0004AC969A5D}`

Represents a collection of Feature Library-based events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AfterFeatureLibraryDocumentCreated(Name As String)` | `void` | Occurs when a new feature library file is created. |
| `AfterFeatureLibraryDocumentRenamed(NewName As String, OldName As String)` | `void` | Occurs when a user executes the Rename command on a feature library file. |
| `AfterFeatureLibraryDocumentDeleted(Name As String)` | `void` | Occurs when a new feature library file is deleted. |
