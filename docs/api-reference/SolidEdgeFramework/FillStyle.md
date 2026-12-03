<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / FillStyle

## FillStyle

*dispinterface* · `{6457BB8F-1AE1-11CF-8ED0-080036062402}`

Defines the fill characteristics of an enclosed object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Description` | `String` | read-only | Returns a user-specified description of the referenced object. |
| `PatternName` | `String` | read/write | Sets and returns the name of the active pattern. |
| `PatternType` | `Long` | read-only | Sets and returns the type of pattern to apply to the referenced FillStyle object. |
| `Color` | `Long` | read/write | Sets and returns the color in which the active object is drawn. |
| `FillBackground` | `Long` | read/write | Sets and returns the background color of the referenced object. |
| `FillColor` | `Long` | read/write | Sets and returns the color with which to fill the background of an object. |
| `Rotation` | `Double` | read/write | For OLE objects, specifies the angle at which the object is rotated along its major axis.  For hatch lines, sets and returns the rotation angle used to display hatch lines. |
| `Spacing` | `Double` | read/write | Sets and returns the distance between the primary hatch lines in a hatch pattern. |
| `Scale` *(hidden)* | `Double` | read/write | Sets or returns the scale for the referenced object. |
| `Units` | `Long` | read/write | Sets and returns the units in which the line width is defined. |
| `Parent` | `String` | read/write | Returns the parent object for the referenced object. |
| `Active` | `String` | read/write | Sets and returns the name of the active style object. |

