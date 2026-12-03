<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISECommandBarControls

## ISECommandBarControls

*interface* · `{5A1831ED-9DA4-11D1-BA98-080036230602}`

Contains all of the buttons and pop-ups on a specific command bar.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | [CommandBar](CommandBar.md) | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Add([Type As Variant], [Id As Variant], [Before As Variant], [Temporary As Variant])` | [CommandBarControl](CommandBarControl.md) | Adds an occurrence of the referenced object. |
| `Item(Index As Variant)` | [CommandBarControl](CommandBarControl.md) | The items in a collection. |
