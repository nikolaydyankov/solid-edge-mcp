<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / GroupStyle

## GroupStyle

*dispinterface* · `{BE6FEAF2-19F0-11CF-9947-08003601B103}`

Represents the editable style characteristics of the associated Group object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `LinearColor` | `Long` | read/write | Sets and returns the group edge color for the referenced style object. |
| `Width` | `Double` | read/write | Returns the width of the referenced object. |
| `Units` | `Long` | read/write | Sets and returns the units in which the line width is defined. |
| `AutoPhase` | `Boolean` | read/write | Specifies whether or not the negative dash gaps for the referenced style object are automatically extended based on the size of the edge. |
| `DashGapCount` | `Long` | read-only | For geometry 2d styles, returns the number of dashes and gaps in the dash definition.  For HatchPatternStyle and LinearStyle objects, returns the DashGap count. |
| `DashStrokePercent` | `Double` | read/write | Sets and returns the percentage of the first dash in the first stroke that needs to be drawn. |
| `LinearName` | `String` | read/write | Sets and returns the linear style for the referenced GroupStyle object. |
| `DashName` | `String` | read/write | Gets/Sets the dash style. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `UseActiveStyle(StyleType As Long)` | `void` | Assigns the current active linear style to the referenced graphic object. |
| `SetDashGap(DashCount As Long, Dashes As SAFEARRAY(Double)*)` | `void` | Defines the dash and gap characteristics of a linear element. |
| `GetDashGap(DashCount As Long, [out] Dashes As SAFEARRAY(Double)*)` | `void` | Returns the dash and gap characteristics of the referenced style object. |
