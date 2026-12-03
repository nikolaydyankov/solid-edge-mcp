<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DISEMouse

## DISEMouse

*dispinterface* · `{CA3F01D1-CDCA-11D1-91C2-08003601BE21}`

Provides interfaces for Visual Basic users to capture user input to process Solid Edge mouse events.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ScaleMode` | `Long` | read/write | Sets and returns the scale mode. |
| `EnabledMove` | `Boolean` | read/write | Sets and returns the enabling of move events for the referenced object. |
| `LastEventWindow` | `Object` | read-only | Returns the last event window for the referenced object. |
| `LastUpEventWindow` | `Object` | read-only | Returns the last up event window. |
| `LastDownEventWindow` | `Object` | read-only | Returns the last down event window. |
| `LastMoveEventWindow` | `Object` | read-only | Returns the last move event window. |
| `LastEventShift` | `Short` | read-only | Returns the last event shift code. |
| `LastUpEventShift` | `Short` | read-only | Returns the last up event shift code. |
| `LastDownEventShift` | `Short` | read-only | Returns the last down event shift code. |
| `LastMoveEventShift` | `Short` | read-only | Returns the last move event shift code. |
| `LastEventButton` | `Short` | read-only | Returns the last event button. |
| `LastUpEventButton` | `Short` | read-only | Returns the last up event button. |
| `LastDownEventButton` | `Short` | read-only | Returns the last down event button. |
| `LastMoveEventButton` | `Short` | read-only | Returns the last move event button. |
| `LastEventX` | `Double` | read-only | Returns the last mouse event x position. |
| `LastEventY` | `Double` | read-only | Returns the last mouse event y position. |
| `LastEventZ` | `Double` | read-only | Returns the last mouse event z position. |
| `LastUpEventX` | `Double` | read-only | Returns the last mouse up event x position. |
| `LastUpEventY` | `Double` | read-only | Returns the last mouse up event y position. |
| `LastUpEventZ` | `Double` | read-only | Returns the last mouse up event z position. |
| `LastDownEventX` | `Double` | read-only | Returns the last mouse down event x position. |
| `LastDownEventY` | `Double` | read-only | Returns the last mouse down event y position. |
| `LastDownEventZ` | `Double` | read-only | Returns the last mouse down event z position. |
| `LastMoveEventX` | `Double` | read-only | Returns the last mouse move event x position. |
| `LastMoveEventY` | `Double` | read-only | Returns the last mouse move event y position. |
| `LastMoveEventZ` | `Double` | read-only | Returns the last mouse move event z position. |
| `WindowTypes` | `Long` | read/write | Sets and returns the Window types. |
| `LastEventType` | `Long` | read-only | Returns the last event window's type. |
| `EnabledDrag` | `Boolean` | read/write | Sets and returns the enabling of drag events. |
| `LocateMode` | `Long` | read/write | Sets and returns the locate mode for the referenced object. |
| `DynamicsMode` | `Long` | read/write | Sets and returns the dynamics mode for the referenced object. |
| `PauseLocate` | `Long` | read/write | Sets and returns the paused locate value. |
| `InterDocumentLocate` | `Boolean` | read/write | Specifies whether to locate keypoints or other objects in documents other than the active document. |
| `LocateFrontToBack` | `Boolean` | read/write | Specifies whether to locate front to back. |
| `PathfinderLocate` | `Boolean` | read/write | Specifies whether to locate when user interacts with pathfinder. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `ClearLocateFilter()` | `void` | Clears the locate filter for the referenced Mouse object. |
| `AddToLocateFilter(lFilter As Long)` | `void` | Specifies what types of objects the Mouse can locate. |
| `PointOnGraphic([out] PointOnGraphicFlag As Long*, [out] PointOnGraphic_X As Double*, [out] PointOnGraphic_Y As Double*, [out] PointOnGraphic_Z As Double*)` | `void` | Returns the actual point on the element returned from a locate operation. |
