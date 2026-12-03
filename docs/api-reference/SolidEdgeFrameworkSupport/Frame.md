<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Frame

## Frame

*dispinterface* · `{E1B49E10-3953-11CE-BB8E-08003601BB4E}`

Contains a set of style properties that specify how a frame is drawn.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ShapeOption` | [FrameShapeConstants](enums.md#frameshapeconstants) | read/write | Sets and returns the shape for the border of the referenced object. |
| `BorderPrinted` | `Boolean` | read/write | Specifies whether or not the border of the referenced frame object is to be printed when the container is printed. |
| `BorderVisible` | `Boolean` | read/write | Specifies whether or not the border of the referenced frame object is visible. |
| `Margin` | `Double` | read/write | Sets and returns the minimum distance from the extents of the OLE object to the extents of the frame boundary. |
| `BorderWidth` | `Double` | read/write | Sets and returns the width of the line used to draw the border of the referenced frame object. |
| `BorderColor` | `Long` | read/write | Sets and returns the color of the border when the BorderVisible property is True. |
| `BorderDashTypeName` | `String` | read/write | Sets and returns the line style to use for the border of the referenced frame object. |

