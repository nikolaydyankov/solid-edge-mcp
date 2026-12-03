<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / DimensionStyles

## DimensionStyles

*dispinterface* · `{EA07BC80-31D6-11CE-93F4-080036373002}`

A collection of DimensionStyle objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Active` | `String` | read/write | Sets and returns the name of the active style object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [DimensionStyle*](DimensionStyle.md) | The items in a collection. |
| `Add(Name As String, Parent As String)` | [DimensionStyle*](DimensionStyle.md) | Adds an occurrence of the referenced object. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
| `AddEx(Name As String, bOverride As Boolean, pSourceDoc As Object)` | `void` | Replaces or copies dimension style from one draft file to another. |
| `IsDimStyleExists(DimensionStyle As String)` | `Boolean` | Returns the status of dimension style present in draft file. |
