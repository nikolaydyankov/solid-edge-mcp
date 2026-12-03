<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / HighlightSet

## HighlightSet

*dispinterface* · `{C2C04ABA-C764-11D2-BEC4-080036B4D502}`

Represents an occurrence of a Highlight set in Assembly, Draft, Part, or Sheet Metal documents.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Color` | `Long` | read/write | Sets and returns the color in which the active object is drawn. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddItem(Item As Object)` | `void` | Adds an item to the specified HighlightSet object. |
| `AddSelected()` | `void` | Adds a selected item to the referenced HighlightSet object. |
| `RemoveItem(Index As Variant)` | `void` | Removes an item to the specified HighlightSet object. |
| `RemoveAll()` | `void` | Removes all objects from the referenced object. |
| `Draw()` | `void` | Draws the referenced HighlightSet object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `SetTransform(Matrix As SAFEARRAY(Double)*)` | `void` | Applies the input linear transfomration to the display of elements in the referenced object with subsequent calls to the Draw method. |
| `ClearTransform()` | `void` | Removes the transformation matrix from the referenced object. |
