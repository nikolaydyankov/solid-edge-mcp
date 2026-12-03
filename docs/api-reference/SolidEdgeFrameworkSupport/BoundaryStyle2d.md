<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / BoundaryStyle2d

## BoundaryStyle2d

*dispinterface* · `{F8CACDE0-2420-11CF-B44E-08003601E84C}`

Provides properties and methods that allow you to change the Fill Style or to override the display characteristics of a Boundary2d object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `FillColor` | `Long` | read/write | Sets and returns the color with which to fill the background of an object. |
| `LinearColor` | `Long` | read/write | Sets and returns the group edge color for the referenced style object. |
| `Width` | `Double` | read/write | Returns the width of the referenced object. |
| `DashName` | `String` | read/write | Sets and returns the named dash style for the referenced object. |
| `Rotation` | `Double` | read/write | For OLE objects, specifies the angle at which the object is rotated along its major axis.  For hatch lines, sets and returns the rotation angle used to display hatch lines. |
| `Scale` | `Double` | read/write | Sets or returns the scale for the referenced object. |
| `Units` | `Long` | read/write | Sets and returns the units in which the line width is defined. |
| `FillType` | `Long` | read-only | Sets and returns the type of the fill style that is associated with the referenced Boundary2d object. |
| `spacing` | `Double` | read/write | Sets and returns the distance between the primary hatch lines in a hatch pattern. |
| `FillName` | `String` | read/write | Sets and returns the name of the Fill Style that is associated with the referenced Boundary2d object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `UseActiveFillStyle()` | `void` | Assigns the active Fill Style to the referenced Boundary2d object. |
