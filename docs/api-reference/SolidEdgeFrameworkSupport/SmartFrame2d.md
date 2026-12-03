<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / SmartFrame2d

## SmartFrame2d

*dispinterface* · `{3C315550-7C28-11CE-A80E-08003601DADA}`

A placeholder for an OLE object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Frame` | [Frame*](Frame.md) | read-only | Returns the Frame object for the referenced SmartFrame2d object. |
| `Style` | [SmartFrame2dStyle*](SmartFrame2dStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `ContentsVisible` | `Boolean` | read/write | Specifies whether or not the contents of the referenced SmartFrame object are to be displayed. |
| `CropRight` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the right side of the frame or view. |
| `CropTop` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the top of the frame or view. |
| `CropBottom` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the bottom of the frame or view. |
| `CropLeft` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the left side of the frame or view. |
| `Description` | `String` | read/write | Returns a user-specified description of the referenced object. |
| `DisplayType` | [DisplayTypeConstants](enums.md#displaytypeconstants) | read/write | Sets and returns the display type for the referenced object. |
| `IsLink` | `Boolean` | read-only | Specifies whether or not the file associated with the referenced SmartFrame2d object was inserted as an OLE link. |
| `IsLinkPublic` | `Boolean` | read/write | Specifies whether or not the file associated with the referenced SmartFrame object is public. |
| `ObjectType` | `String` | read-only | Returns the type of the object contained in the referenced SmartFrame2d object. |
| `ObjectVerbsCount` | `Long` | read-only | Returns the number of verbs supported by the referenced object. |
| `ProtectFromSelection` | `Boolean` | read/write | Specifies whether or not the referenced object can be selected by a mouse click. |
| `RotationAngle` | `Double` | read/write | Sets and returns the angle, in radians, at which the object is rotated along its major axis. |
| `ScaleFactor` | `Double` | read/write | Sets and returns the scale factor between an object and its source document. |
| `Object` | `Object` | read-only | Returns the dispatch interface associated with the site. |
| `AutomaticLinkUpdate` | `Boolean` | read/write | Determines the behavior of the OLE object if it is linked in the frame. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `ShapeOption` | [FrameShapeConstants](enums.md#frameshapeconstants) | read/write | Sets and returns the shape for the border of the referenced object. |
| `BorderPrinted` | `Boolean` | read/write | Specifies whether or not the border of the referenced frame object is to be printed when the container is printed. |
| `BorderVisible` | `Boolean` | read/write | Specifies whether or not the border of the referenced frame object is visible. |
| `Margin` | `Double` | read/write | Sets and returns the minimum distance from the extents of the OLE object to the extents of the frame boundary. |
| `BorderWidth` | `Double` | read/write | Sets and returns the width of the line used to draw the border of the referenced frame object. |
| `BorderColor` | `Long` | read/write | Sets and returns the color of the border when the BorderVisible property is True. |
| `BorderDashTypeName` | `String` | read/write | Sets and returns the line style to use for the border of the referenced frame object. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `LinkMoniker([WantDisplayableVersion As Variant])` | `String` | Retrieves a composite moniker to the linked OLE object. |
| `ObjectVerbs([Index As Variant])` | `String` | Determines the available verbs for a give object. |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Returns the origin for the referenced object. |
| `SetOrigin(x As Double, y As Double)` | `void` | Redefines the offset between the lower left corner of the window and the object's origin. |
| `ChangeCrop(top As Double, bottom As Double, left As Double, right As Double)` | `void` | Modifies the frame cropping around an OLE object. |
| `CreateLink([SourceDoc As Variant], [SourceItem As Variant])` | `void` | Creates a linked object from the contents of a file. |
| `CreateEmbed([SourceDoc As Variant], [ObjectType As Variant])` | `void` | Creates an embedded object in the referenced SmartFrame2d object. |
| `DoVerb([DoVerb As Variant])` | `void` | Executes an OLE object's verb. |
| `Fit()` | `void` | Changes the scale of the referenced object to fit within a frame. |
| `Update()` | `void` | Updates the referenced object. |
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
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `SetKeyPoint(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the position for a specified key point. |
