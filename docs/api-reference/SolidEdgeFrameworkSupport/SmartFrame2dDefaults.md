<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / SmartFrame2dDefaults

## SmartFrame2dDefaults

*dispinterface* · `{DE812120-39EE-11CE-BB8E-08003601BB4E}`

A set of default properties that are used when an OLE object is attached to a SmartFrame2d object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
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

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOrigin([out] xOrigin As Double*, [out] yOrigin As Double*)` | `void` | Returns the origin for the referenced object. |
| `SetOrigin(xOrigin As Double, yOrigin As Double)` | `void` | Redefines the offset between the lower left corner of the window and the object's origin. |
