<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Window

## Window

*dispinterface* · `{E68F7241-C6A7-11CE-A434-0800367E0502}`

Provides support for adjusting the size of the actual viewing area.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Caption` | `String` | read/write | Sets and returns the caption of the referenced object. |
| `Environment` | `String` | read/write | Returns the Environment object for the referenced Window object. |
| `Height` | `Int` | read/write | Returns the height of the referenced object. |
| `hWnd` | `Long` | read-only | Returns the window handle for the referenced object. |
| `Index` | `Int` | read-only | Returns the numeric index for the active object. |
| `Left` | `Int` | read/write | Specifies the distance (in twips) between the internal left edge of an object and the left edge of its container. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `SelectSet` | [SelectSet*](SelectSet.md) | read-only | Returns the current selection set for the referenced document. |
| `Top` | `Int` | read/write | Sets and returns the distance from the top of the screen to the top of the referenced object or control. |
| `Type` | `String` | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Width` | `Int` | read/write | Returns the width of the referenced object. |
| `WindowNumber` | `Int` | read-only | Returns the window number of the referenced Window object. |
| `WindowState` | `Int` | read/write | Returns or sets the state of the referenced window. |
| `Icon` | `Long` | read-only | Returns the collapse icon handle (HICON) for the referenced Window object. |
| `UsableHeight` | `Int` | read-only | Returns the height of the usable vertical space in the application window. |
| `UsableWidth` | `Int` | read-only | Returns the width of the usable horizontal space in the application window area. |
| `View` | [View*](View.md) | read-only | Returns the View object for the referenced Window ojbect. |
| `DrawHwnd` | `Long` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Floating` | `Boolean` | read-only | Returns an indicator of whether the window is docked to the main application or not. |
| `WidthEx` | `Int` | read/write | Returns the width of the Modeling view. |
| `HeightEx` | `Int` | read/write | Returns the height of the Modeling view. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Activate()` | `void` | Makes the referenced object the active one. |
| `ActivateNext()` | `void` | Makes the window after the referenced one the active window. |
| `ActivatePrevious()` | `void` | Makes the window before the referenced one the active window. |
| `Close([SaveChanges As Variant], [Filename As Variant], [RouteWorkbook As Variant])` | `void` | Closes the referenced object. |
| `PrintOut()` | `void` | Prints the contents of the referenced object. |
| `Paste()` | `void` | Copies the data from the system clipboard to the referenced object. |
| `FloatWindow()` | `void` | Detaches the window from the application and floats it in its own frame. |
| `DockWindow()` | `void` | Docks the window to the main application frame window. |
