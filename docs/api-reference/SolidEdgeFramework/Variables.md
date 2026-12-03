<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Variables

## Variables

*dispinterface* · `{7647EDC6-19D6-11CF-BCFB-0800368A1102}`

A collection of Variable objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Int` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `Add(pName As String, pFormula As String, [UnitsType As Variant])` | `Object` | Adds an occurrence of the referenced object. |
| `AddFromClipboard(pName As String, [UnitsType As Variant])` | `Object` | Creates a variable from the clipboard. |
| `Edit(pName As String, pFormula As String)` | `void` | Edits the formula for the referenced Variable object. |
| `EditFromClipboard(pName As String)` | `void` | Edits the formula for the referenced Variable object. |
| `PutName(pVariable As Object, pName As String)` | `void` | Changes the name of the referenced Variable object. |
| `GetName(pVariable As Object)` | `String` | Returns the name of the referenced Variable object. |
| `Translate(pName As String)` | `Object` | Returns the corresponding Variable object with a specified variable name. |
| `Query(pFindCriterium As String, [NamedBy As Variant], [VarType As Variant], [CaseInsensitive As Variant])` | `Object` | Queries for Variable objects from a filter on the name, and returns a VariableList object. |
| `GetFormula(wcpName As String)` | `String` | Returns the name of the formula used by the referenced Variable object. |
| `GetDisplayName(pVariable As Object)` | `String` |  |
| `GetSystemName(pVariable As Object)` | `String` |  |
| `CopyToClipboard(bsName As String)` | `void` |  |
