<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Groups

## Groups

*dispinterface* · `{C1430B85-CE5D-11CE-9472-0800361C0602}`

A collection of Group objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Group*](Group.md) | The items in a collection. |
| `Add([Name As Variant])` | [Group*](Group.md) | Adds an occurrence of the referenced object. |
| `Remove(Index As Variant)` | `void` | Removes a specified object from the referenced collection. |
| `AddEmptyGroup()` | [Group*](Group.md) |  |
