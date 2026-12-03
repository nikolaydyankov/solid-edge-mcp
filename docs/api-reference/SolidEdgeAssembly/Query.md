<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Query

## Query

*dispinterface* · `{AB912984-52B5-11D4-B995-0004AC969177}`

Represents an instance of a Query on an associated AssemblyDocument object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Scope` | [QueryScopeConstants](enums.md#queryscopeconstants) | read/write | Returns the scope (all, hidden, selected, or shown) for the referenced Query object. |
| `SearchSubassemblies` | `Boolean` | read/write | Specifies whether or not subassemblies should be searched when performing the query associated with the referenced Query object. |
| `LoadSubassemblies` | `Boolean` | read/write | Specifies whether or not subassemblies should be loaded to perform a query for the referenced Query object. |
| `CriteriaCount` | `Long` | read-only | Returns the number of criteria specified for the referenced Query object. |
| `Criteria` | `Variant` | read-only | Returns the criteria for the referenced Query object. |
| `MatchesCount` | `Long` | read-only | Returns the number of matches found be performing the query associated with the referenced Query object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddCriteria(QueryProperty As QueryPropertyConstants, CustomPropertyName As String, QueryCondition As QueryConditionConstants, Value As Variant)` | `void` | Adds new criteria to the referenced Query object. |
| `RemoveCriteria(QueryProperty As QueryPropertyConstants, CustomPropertyName As String, QueryCondition As QueryConditionConstants, Value As Variant)` | `void` | Removes a specified criteria from the query associated with the referenced Query object. |
| `RemoveAllCriteria()` | `void` | Removes all criteria associated with the referenced Query object. |
| `CopyToClipboard()` | `void` | Copies the referenced object to the operating system clipboard. |
| `PopulateFromClipboard()` | `void` | Populates the query criteria from the operating system clipboard. |
