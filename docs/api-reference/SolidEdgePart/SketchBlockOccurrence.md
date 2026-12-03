<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SketchBlockOccurrence

## SketchBlockOccurrence

*dispinterface* · `{CD8078B0-BB16-41AD-8BD9-7BDDFBB37D8D}`

Represents an occurrence of a block view.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `MemberReference(Member As Object)` | [Reference*](../SolidEdgeFramework/Reference.md) | read-only | Creates an object that refers to the specified object in the context of the block occurrence |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `OriginReference` | [Reference*](../SolidEdgeFramework/Reference.md) | read-only | Creates an object that refers to the origin point in the context of the block occurrence |
| `ScaleFactor` | `Double` | read-only | Returns the scale of the block occurrence. |
| `RotationAngle` | `Double` | read-only | Returns the rotation angle of the block occurrence. |
| `LineColor` | `Long` | read/write | Set the block line color of the block occurrence. |
| `Block` | [SketchBlock*](SketchBlock.md) | read/write | Returns or sets the block associated with the block occurrence. |
| `BlockView` | [SketchBlockView*](SketchBlockView.md) | read/write | Returns or sets the block view associated with a block occurrence. |
| `BlockLabelOccurrences` | [SketchBlockLabelOccurrences*](SketchBlockLabelOccurrences.md) | read-only | Collection of block label occurrences |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Unblock()` | `void` | Converts a block occurrence to its contents (deletes the occurrence) |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `Scale(Factor As Double)` | `void` | Scales the referenced object by a specified factor. |
| `Rotate(Angle As Double, x As Double, y As Double)` | `void` | Rotates the referenced object about the point specified by the angle in radians. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` | `Object` | Copies the referenced object to a specified location, creating a new instance of the object with the same property values as the original. |
| `Mirror(x1 As Double, y1 As Double, x2 As Double, y2 As Double, [BooleanCopyFlag As Variant])` | `Object` | Copies the referenced object about an axis. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `SetOrigin(x As Double, y As Double)` | `void` | Set the origin position of the block occurrence. |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Get the origin position of the block occurrence. |
| `OccurrenceToBlockView(xOccurrence As Double, yOccurrence As Double, [out] xBlockView As Double*, [out] yBlockView As Double*)` | `void` | Convert occurrence coordinates to block view coordinates. |
| `BlockViewToOccurrence(xBlockView As Double, yBlockView As Double, [out] xOccurrence As Double*, [out] yOccurrence As Double*)` | `void` | Convert block view coordinates to occurrence coordinates. |
