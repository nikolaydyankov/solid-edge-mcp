<!-- SEPreviewLib (SEPreview.tlb) -->
[SEPreviewLib](README.md) / _DSEPreview

## _DSEPreview

*dispinterface* · `{5D316545-5FF6-4FA9-9C76-5C96793C256A}`

Dispatch interface for SEPreview Control

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Filename` | `String` |  | Returns/sets the filename of the model data to viewed |
| `BackgroundColor` | `OLE_COLOR` |  | Returns/sets the background color of the control |
| `BackColor` | `OLE_COLOR` |  | Returns/sets the background color of the control |
| `PartFile` | `String` |  | Returns/sets the Part file to be viewed |
| `DraftFile` | `String` |  | Returns/sets the Draft file preview data to be viewed |
| `DisplayMode` | `String` |  | Returns/sets the display/rendering mode for the model data (Wireframe,Outline,VisibleEdge,Smooth,SmoothVisible) |
| `ViewType` | `String` |  | Returns/sets the view orientation (Top,Front,Right,Isometric,Bottom,Back,Left) |
| `ViewPerspective` | `Long` |  | Returns/sets a flag indicating if perspective is enabled for the current view |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Fit()` | `void` | Fits the model to the view |
| `SetGradientBackground(ColorOne As OLE_COLOR, ColorTwo As OLE_COLOR)` | `void` | Returns the two color gradient background attributes |
