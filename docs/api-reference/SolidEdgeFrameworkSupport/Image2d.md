<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Image2d

## Image2d

*dispinterface* · `{E854D8E3-D4DA-4D87-A1E8-E1E2D98526EB}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `LockAspectRatio` | `Boolean` | read/write |  |
| `ResetAspectRatio` | `Boolean` | read/write |  |
| `FlipHorizontal` | `Boolean` | read/write |  |
| `FlipVertical` | `Boolean` | read/write |  |
| `ShowBorder` | `Boolean` | read/write | Gets and sets TRUE/FALSE for ShowBorder enabled/disabled |
| `BorderColor` | `Long` | read/write | Gets and sets the border color as a COLORREF int. |
| `BorderWidth` | `Double` | read/write | Gets and sets the width of the border in mm. |
| `BorderStyleName` | `String` | read/write | Gets and sets the linear style name of the border. |
| `BorderTypeName` | `String` | read/write | Gets and sets the dash style name of the border. |
| `Width` | `Double` | read/write |  |
| `Height` | `Double` | read/write |  |
| `Angle` | `Double` | read/write |  |
| `Opacity` | `Int` | read/write |  |
| `IsLink` | `Boolean` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ImageFileName` | `String` | read-only | Returns the image file name. |
| `Decal` | `Boolean` | read-only | Returns whether or not the image is a decal. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Gets the lower left point of the rectangular image border. |
| `SetOrigin(x As Double, y As Double)` | `void` | Sets the lower left point of the rectangular image border. |
| `GetTransparentColor([out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*)` | `void` |  |
| `SetTransparentColor(fRed As Single, fGreen As Single, fBlue As Single)` | `void` |  |
| `Update()` | `void` |  |
| `DoVerb([DoVerb As Variant])` | `void` |  |
| `SaveImageAs(FilePath As String)` | `void` | Saves image with provided file name. |
