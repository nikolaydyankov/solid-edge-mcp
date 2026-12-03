<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Symbol2d

## Symbol2d

*dispinterface* · `{77BAB3C5-C118-11CE-A0C6-080036C91102}`

Allows you to review or manipulate the symbol geometry, the attachment between a symbol and a source document, and the user property.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Style` | `Object` | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `UseSymbolLayer` | `Boolean` | read/write | Sets and returns the Use_Symbol_Layer flag for the referenced Symbol2d object. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Angle` | `Double` | read/write | Sets and returns the angular rotation of the referenced object. |
| `ScaleFactorLock` | `Boolean` | read/write | Specifies whether or not the scale factor of the referenced Symbol2d object is locked. |
| `Quantity` | `Long` | read/write | Sets and returns the number of occurrences of an object. |
| `User` | `Object` | read-only | Returns the user attribute set for the referenced Symbol2d object. |
| `ScaleFactor` | `Double` | read/write | Sets and returns the scale factor between an object and its source document. |
| `DisplayType` | [DisplayTypeConstant](enums.md#displaytypeconstant) | read/write | Sets and returns the display type for the referenced object. |
| `NestedDisplay` | `Boolean` | read/write | Sets and returns the placeholder display behavior when the associated attachment is nested. |
| `ContentsLocatable` | `Boolean` | read/write | Specifies whether or not the referenced Symbol2d object's contents can be located. |
| `SourceDoc` | `String` | read-only | Returns the file name of the document used as a template for the referenced object. |
| `Class` | `String` | read-only | Returns the class description of the source document for the referenced Symbol2d object. |
| `Object` | `Object` | read-only | Returns the dispatch interface associated with the site. |
| `OLEType` | [OLEInsertionTypeConstant](enums.md#oleinsertiontypeconstant) | read-only | Returns the insertion type for the referenced object. |
| `UpdateOptions` | [OLEUpdateOptionConstant](enums.md#oleupdateoptionconstant) | read/write | Sets and returns the update status of an OLE object when the source is modified. |
| `ObjectVerbsCount` | `Long` | read-only | Gets the number of verbs supported by an object. |
| `AlternatePath` | `String` | read/write | Sets and returns an alternate path to access the source file for the referenced Symbol2d object. |
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `MemberReference(Member As Object)` | `Object` | read-only | Creates an object that refers to the specified object in the context of the symbol occurrence |
| `SourceDocument` | `Object` | read-only | Returns the embedded or linked Draft document. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOrigin([out] Ox As Double*, [out] Oy As Double*)` | `void` | Returns the origin for the referenced object. |
| `SetOrigin(Ox As Double, Oy As Double)` | `void` | Redefines the offset between the lower left corner of the window and the object's origin. |
| `GetRotations([out] Xx As Double*, [out] Xy As Double*, [out] Yx As Double*, [out] Yy As Double*)` | `void` | Returns the rotation vectors from a source document to the placeholder. |
| `SetRotations(Xx As Double, Xy As Double, Yx As Double, Yy As Double)` | `void` | Sets the rotation from a source document to the placeholder. |
| `Update()` | `void` | Updates the referenced object. |
| `DoVerb([verb As Variant])` | `void` | Executes an OLE object's verb, such as Open, for an operation such as editing. |
| `ObjectVerbs([Index As Variant])` | `String` | Returns the number of verbs supported by the referenced object. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `Scale(Factor As Double)` | `void` | Scales the referenced object by a specified factor. |
| `Rotate(Angle As Double, x As Double, y As Double)` | `void` | Rotates the referenced object about the point specified by the angle in radians. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` | `Object` | Copies the referenced object to a specified location, creating a new instance of the object with the same property values as the original. |
| `Mirror(X1 As Double, Y1 As Double, X2 As Double, Y2 As Double, [BooleanCopyFlag As Variant])` | `Object` | Copies the referenced object about an axis. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeyPointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `SetKeyPoint(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the position for a specified key point. |
| `ConvertToGroup()` | `void` |  |
