<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / BlockLabel

## BlockLabel

*dispinterface* · `{B52B0E3F-6287-4993-9AAC-64AB57B8BDD5}`

Represents a block label.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `value` | `String` | read/write | Default value of label |
| `Description` | `String` | read/write | Description of block label |
| `Angle` | `Double` | read/write | Angle of text string in radians |
| `Prompt` | `Boolean` | read/write | Whether or not user should be prompted for label value on creation of block occurrence |
| `OriginLocation` | [BlockLabelOriginLocationConstants](../SolidEdgePart/enums.md#blocklabeloriginlocationconstants) | read/write | Specifies the location of the origin with respect to the label text. |
| `VisibleInOccurrence` | `Boolean` | read/write | Whether or not a label displays in the context of a block occurrence |
| `Global` | `Boolean` | read/write | Whether or not a label has the same value in all block occurrences |
| `PositionLocked` | `Boolean` | read/write | Whether or not the label origin can be changed in the context of a block occurrence |
| `style` | [DimStyle*](../SolidEdgeFrameworkSupport/DimStyle.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetOrigin(x As Double, y As Double)` | `void` | Sets origin of block label |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Gets origin of block label |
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
