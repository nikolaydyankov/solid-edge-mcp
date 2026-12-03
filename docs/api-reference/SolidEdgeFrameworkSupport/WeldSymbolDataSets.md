<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / WeldSymbolDataSets

## WeldSymbolDataSets

*dispinterface* · `{B3CEC7F0-34A4-11CF-848F-080036373002}`

A collection of WeldSymbolDataSet objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [WeldSymbolDataSet*](WeldSymbolDataSet.md) | The items in a collection. |
| `Add(Name As String)` | [WeldSymbolDataSet*](WeldSymbolDataSet.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
