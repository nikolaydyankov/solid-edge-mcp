<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / CommandBars

## CommandBars

*dispinterface* · `{1D3DA501-9BFF-11D1-BA96-080036230602}`

A collection of all of the command bars within a specific environment.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ActiveMenuBar` | [CommandBar*](CommandBar.md) | read-only | Returns the active menu bar. |
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `DisplayTooltips` | `Boolean` | read/write | Specifies whether or not Tool Tips are displaye for the referenced CommandBar object. |
| `LargeButtons` | `Boolean` | read/write | Specifies whether or not large buttons are displayed for the referenced CommandBar object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Add([Name As Variant], [Position As Variant], [MenuBar As Variant], [Temporary As Variant])` | [CommandBar*](CommandBar.md) | Adds an occurrence of the referenced object. |
| `FindControl([Type As Variant], [Id As Variant], [Tag As Variant], [Visible As Variant])` | [CommandBarControl*](CommandBarControl.md) | Finds the referenced command bar control within the current environment. |
| `Item(Index As Variant)` | [CommandBar*](CommandBar.md) | The items in a collection. |
