<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / CommandBarButton

## CommandBarButton

*dispinterface* · `{1D3DA505-9BFF-11D1-BA96-080036230602}`

Represents buttons on toolbars and menus.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `BeginGroup` | `Boolean` | read/write | Specifies whether or not a button has a dividing bar on its left-hand side. |
| `BuiltIn` | `Boolean` | read-only | Specifies whether the control is a built-in command or a standard Solid Edge commnd. |
| `BuiltInFace` | `Boolean` | read/write | Returns whether or not the current face is the control’s built-in face. |
| `Caption` | `String` | read/write | Sets and returns the caption of the referenced object. |
| `DescriptionText` | `String` | read/write | Sets and returns the description of the referenced button. |
| `Enabled` | `Boolean` | read/write | Specifies whether or not the specified object is enabled. |
| `FaceId` | `Long` | read/write | Defines the ID number for the button face of the referenced object. |
| `Height` | `Long` | read-only | Returns the height of the referenced object. |
| `HelpContextId` | `Long` | read/write | Sets or returns the Help Context ID number for the Help topic that is attached to the referenced object. |
| `HelpFile` | `String` | read/write | Sets or returns the Help file that is attached to the referenced object. |
| `Id` | `Long` | read-only | Returns the ID for the referenced built-in command bar control. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Left` | `Long` | read-only | Specifies the distance (in twips) between the internal left edge of an object and the left edge of its container. |
| `OnAction` | `String` | read/write | Sets or returns the name of the macro to run when the user clicks a command bar control or when the Execute method on the control is run. |
| `ParameterText` | `String` | read/write | Sets or returns the parameters used by Solid Edge when running built-in controls. |
| `Parent` | [CommandBar*](CommandBar.md) | read-only | Returns the parent object for the referenced object. |
| `ShortcutText` | `String` | read/write | Defines the shortcut key text that is displayed next to the referenced button control. |
| `Tag` | `String` | read/write | Defines information about the referenced control. |
| `TooltipText` | `String` | read/write | Sets and returns the string to be used as the tooltip for the referenced control. |
| `Top` | `Long` | read-only | Sets and returns the distance from the top of the screen to the top of the referenced object or control. |
| `Type` | [SeControlType](enums.md#secontroltype) | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Width` | `Long` | read-only | Returns the width of the referenced object. |
| `CommandBarButtonEvents` | [CommandBarButtonEvents*](CommandBarButtonEvents.md) | read-only | Returns a CommandBarButtonEvents object. |
| `State` | [SeButtonState](enums.md#sebuttonstate) | read/write | Defines the current state of the referenced button. |
| `Style` | [SeButtonStyle](enums.md#sebuttonstyle) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete([Temporary As Variant])` | `void` | Deletes the referenced object. |
| `Execute()` | `void` | Runs either the built-in command that is assigned to the referenced button or the macro defined by the OnAction property. |
| `Help()` | `void` | Displays help for the referenced control. |
| `LoadFace(Face As String)` | `void` | Places a bitmap on the referenced control. |
