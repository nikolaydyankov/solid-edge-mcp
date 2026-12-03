<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / NamedViews

## NamedViews

*dispinterface* · `{5316A1D8-6A47-4BD2-955F-A28869A77277}`

Automation interface for IJNameMgr.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of NamedViews |
| `Names` | `SAFEARRAY(String)` | read-only | Returns a SAFEARRAY containing the name of the NamedViews |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Create(Name As String)` | [NamedView*](NamedView.md) | Create and return a NamedView of the given name |
| `GetByName(Name As String)` | [NamedView*](NamedView.md) | Given the name of a NamedView, return the NamedView object |
| `Remove(Name As String)` | `void` | Given the name of a NamedView, remove that NamedView's object |
| `Rename(currName As String, NewName As String)` | `void` | Given the current name of a NamedView, and a new name, rename that NamedView |
| `Item(Index As Variant)` | [NamedView*](NamedView.md) | Get the Named View object at the given index |
