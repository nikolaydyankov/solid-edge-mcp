<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / DrawingViewStyles

## DrawingViewStyles

*dispinterface* · `{7EBC92E6-1F97-4C0C-9EC5-CADE8FF85290}`

A collection of DrawingViewStyle objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Active` | `String` | read/write | Sets and returns the name of the active style object. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Add(Name As String, Parent As String)` | [DrawingViewStyle*](DrawingViewStyle.md) | Adds an occurrence of the referenced object. |
| `Item(Index As Variant)` | [DrawingViewStyle*](DrawingViewStyle.md) | The items in a collection. |
| `Remove(Name As String)` | `void` | Removes a specified object from the referenced collection. |
