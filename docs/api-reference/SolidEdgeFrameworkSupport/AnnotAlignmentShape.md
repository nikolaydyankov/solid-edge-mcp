<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / AnnotAlignmentShape

## AnnotAlignmentShape

*dispinterface* · `{BC9F13A1-5702-4102-85CE-060AB77642C0}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `ClosedAlignmentShape` | `Long` | read-only | This function returns true if alignment shape is closed. |
| `UniformSpacing` | `Long` | read/write | This property will set and get uniform spacing on alignment shape. |
| `MinimumSpacing` | `Long` | read/write | This property will set and get minimum spacing option on alignment shape. |
| `MinimumSpacingValue` | `Double` | read/write | This property will set and get value of minimum spacing for alignment shape. |
| `VertexCount` | `Int` | read-only | This function returns number of points of alignment shape geometry. |
| `DrawingView` | `Object` | read/write | This property will get and set drawing view to which alignment shape is connected. |
| `ItemNumberDirection` | [DimItemNumDirConstants](enums.md#dimitemnumdirconstants) | read/write | This property will get and set direction of item numbers for part list balloons connected to alignment shape. |
| `FirstBalloon` | `Object` | read/write | This property will get and set balloon from which numbering for part list balloons will start. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `GetGeometry([out] ppPointsX As SAFEARRAY(Double)*, [out] ppPointsY As SAFEARRAY(Double)*)` | `void` | This function returns geometry of alignment shape in form of x-y coordinates of points. |
| `InsertVertex(PointsX As Double, PointsY As Double)` | `void` | This function inserts new vertex at a location on alignment shape nearest from point formed by above x-y coordinates. |
| `RemoveVertex(nIndex As Int)` | `void` | This function removes vertex at particular index. Indices are 0 based. |
| `ModifyVertex(nIndex As Int, dNexX As Double, dNewY As Double)` | `void` | This function assigns dNexX  and dNexY value to x and y coordinates of vertex at index “nIndex”. |
