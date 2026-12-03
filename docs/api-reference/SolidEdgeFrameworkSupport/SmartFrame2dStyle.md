<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / SmartFrame2dStyle

## SmartFrame2dStyle

*dispinterface* · `{0D6DD130-37AD-11CE-BB8E-08003601BB4E}`

Holds properties to be used to determine the behavior of a SmartFrame2d object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `BehaviorDefaults` | [SmartFrame2dDefaults*](SmartFrame2dDefaults.md) | read-only | Returns the SmartFrame2dDefaults object for the referenced SmartFrame2d object. |
| `FrameDefaults` | [Frame*](Frame.md) | read-only | Returns a Frame object that contains the default visual properties of the Frame's border and background. |
| `LocateChildren` | `Boolean` | read/write | Specifies whether or not the associated SmartFrame can be located by a spot anywhere within the range of the SmartFrame. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Placement` | [PlacementMethodConstants](enums.md#placementmethodconstants) | read/write | Sets and returns the preferred method of placement for the referenced SmartFrame2d object. |
| `Printed` | `Boolean` | read/write | Specifies whether or not the OLE object (and its frame) is printed when the container is printed. |
| `SizeMode` | [SizeModeConstants](enums.md#sizemodeconstants) | read/write | Sets and returns the mode that defines what the frame should do when the OLE object's extents change. |
| `ShapeOption` | [FrameShapeConstants](enums.md#frameshapeconstants) | read/write | Sets and returns the shape for the border of the referenced object. |
| `BorderPrinted` | `Boolean` | read/write | Specifies whether or not the border of the referenced frame object is to be printed when the container is printed. |
| `BorderVisible` | `Boolean` | read/write | Specifies whether or not the border of the referenced frame object is visible. |
| `Margin` | `Double` | read/write | Sets and returns the minimum distance from the extents of the OLE object to the extents of the frame boundary. |
| `BorderWidth` | `Double` | read/write | Sets and returns the width of the line used to draw the border of the referenced frame object. |
| `BorderColor` | `Long` | read/write | Sets and returns the color of the border when the BorderVisible property is True. |
| `BorderDashTypeName` | `String` | read/write | Sets and returns the line style to use for the border of the referenced frame object. |
| `ContentsVisible` | `Boolean` | read/write | Specifies whether or not the contents of the referenced SmartFrame object are to be displayed. |
| `CropBottom` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the bottom of the frame or view. |
| `CropLeft` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the left side of the frame or view. |
| `CropRight` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the right side of the frame or view. |
| `CropTop` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the top of the frame or view. |
| `IsLinkPublic` | `Boolean` | read/write | Specifies whether or not the file associated with the referenced SmartFrame object is public. |
| `ProtectFromSelection` | `Boolean` | read/write | Specifies whether or not the referenced object can be selected by a mouse click. |
| `Rotation` | `Double` | read/write | For OLE objects, specifies the angle at which the object is rotated along its major axis.  For hatch lines, sets and returns the rotation angle used to display hatch lines. |
| `ScaleFactor` | `Double` | read/write | Sets and returns the scale factor between an object and its source document. |
| `UpdateOption` | [UpdateOptionConstants](enums.md#updateoptionconstants) | read/write | Sets and returns the update status of an OLE object when the source is modified. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOrigin([out] xOrigin As Double*, [out] yOrigin As Double*)` | `void` | Returns the origin for the referenced object. |
| `SetOrigin(xOrigin As Double, yOrigin As Double)` | `void` | Redefines the offset between the lower left corner of the window and the object's origin. |
