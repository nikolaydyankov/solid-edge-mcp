<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / TableStyles

## TableStyles

*dispinterface* · `{677E1D05-A823-489F-A329-2CBF77CD3CA5}`

A collection of TableStyle objects.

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
| `Add(Name As String, Parent As String)` | [TableStyle*](TableStyle.md) | Adds an occurrence of the referenced object. |
| `Item(Index As Variant)` | [TableStyle*](TableStyle.md) | The items in a collection. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
