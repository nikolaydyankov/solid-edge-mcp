<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / CommandBar

## CommandBar

*dispinterface* · `{1D3DA502-9BFF-11D1-BA96-080036230602}`

Represents all menus, toolbars, and pop-up menus in Solid Edge.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `BuiltIn` | `Boolean` | read-only | Specifies whether the control is a built-in command or a standard Solid Edge commnd. |
| `Controls` | [CommandBarControls*](CommandBarControls.md) | read-only | Returns the CommandBarControls object that contains the buttons associated with the referenced object. |
| `Enabled` | `Boolean` | read/write | Specifies whether or not the specified object is enabled. |
| `Height` | `Long` | read/write | Returns the height of the referenced object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Left` | `Long` | read/write | Specifies the distance (in twips) between the internal left edge of an object and the left edge of its container. |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `NameLocal` | `String` | read/write | Sets and returns the name of a command bar as it is displayed in the language version of Solid Edge. |
| `Parent` | [Environment*](Environment.md) | read-only | Returns the parent object for the referenced object. |
| `Position` | [SeBarPosition](enums.md#sebarposition) | read/write | Sets and returns the position of the referenced CommandBar object. |
| `Top` | `Long` | read/write | Sets and returns the distance from the top of the screen to the top of the referenced object or control. |
| `Type` | [SeBarType](enums.md#sebartype) | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Width` | `Long` | read/write | Returns the width of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `FindControl([Type As Variant], [Id As Variant], [Tag As Variant], [Visible As Variant], [Recursive As Variant])` | [CommandBarControl*](CommandBarControl.md) | Finds the referenced command bar control within the current environment. |
| `Reset()` | `void` | Clears RoutingSlip and Accelerator objects.  For CommandBar objects, returns the built-in command bar to a default configuration. |
| `ShowPopup([x As Variant], [y As Variant])` | `void` | Displays the referenced command bar as a shortcut menu at the specified coordinates or at the current pointer location. |
