<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISECommandBarButton

## ISECommandBarButton

*interface* · inherits [ISECommandBarControl](ISECommandBarControl.md) · `{5A1831F1-9DA4-11D1-BA98-080036230602}`

Represents buttons on toolbars and menus.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `CommandBarButtonEvents` | [CommandBarButtonEvents](CommandBarButtonEvents.md) | read-only | Returns a CommandBarButtonEvents object. |
| `State` | [SeButtonState](enums.md#sebuttonstate) | read/write | Defines the current state of the referenced button. |
| `Style` | [SeButtonStyle](enums.md#sebuttonstyle) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |

