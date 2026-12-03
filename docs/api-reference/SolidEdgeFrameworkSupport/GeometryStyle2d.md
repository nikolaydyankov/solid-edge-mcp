<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / GeometryStyle2d

## GeometryStyle2d

*dispinterface* · `{D175E580-19F0-11CF-9947-08003601B103}`

Controls geometric characteristics for 2-D geometry objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `LinearColor` | `Long` | read/write | Sets and returns the group edge color for the referenced style object. |
| `Width` | `Double` | read/write | Returns the width of the referenced object. |
| `Units` | `Long` | read/write | Sets and returns the units in which the line width is defined. |
| `AutoPhase` | `Boolean` | read/write | If True, specifies that the negative dash gaps for the referenced style object are automatically extended based on the size of the edge. |
| `DashGapCount` | `Long` | read-only | Returns the number of dashes and gaps in the dash definition. |
| `DashStrokePercent` | `Double` | read/write | Sets or returns the percentage of the first dash in the first stroke that needs to be drawn. |
| `LinearName` | `String` | read/write | Sets and returns the linear style for the referenced object. |
| `DashName` | `String` | read/write | Sets and returns the named dash style for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `UseActiveStyle(ForFutureUse As Long)` | `void` | Assigns the current active linear style to the referenced graphic object. |
| `SetDashGap(DashCount As Long, Dashes As SAFEARRAY(Double)*)` | `void` | Defines the dash and gap characteristics of a linear element. |
| `GetDashGap(DashCount As Long, [out] Dashes As SAFEARRAY(Double)*)` | `void` | Returns the dash and gap characteristics of the referenced style object. |
