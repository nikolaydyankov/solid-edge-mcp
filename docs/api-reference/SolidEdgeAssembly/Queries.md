<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Queries

## Queries

*dispinterface* · `{DC6EFC2A-52B5-11D4-B995-0004AC969177}`

Represents a collection of Query objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `QueryName(Query As Query*)` | `String` | read-only | Returns the name of a specified Query object. |
| `QuickQuery` | [Query*](Query.md) | read-only | Returns the query items for the criteria associated with the referenced Query object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Query*](Query.md) | The items in a collection. |
| `Add(QueryName As String)` | [Query*](Query.md) | Adds an occurrence of the referenced object. |
| `Remove(QueryName As String)` | `void` | Removes a specified object from the referenced collection. |
| `Rename(OldQueryName As String, NewQueryName As String)` | `void` | Assigns a new name to the specified object. |
| `Cut(QueryName As String)` | `void` | Moves the referenced object to the system clipboard. |
| `Paste(QueryName As String)` | [Query*](Query.md) | Copies the data from the system clipboard to the referenced object. |
