<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / LinearStyle

## LinearStyle

*dispinterface* · `{0C60FBA0-FFE3-11CD-A82A-08003601E855}`

Consists of the information required to represent a line graphically.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Parent` | `String` | read/write | Returns the parent object for the referenced object. |
| `Description` | `String` | read-only | Returns a user-specified description of the referenced object. |
| `Units` | [StyleUnitsConstant](enums.md#styleunitsconstant) | read/write | Sets and returns the units in which the line width is defined. |
| `Color` | `Long` | read/write | Sets and returns the color in which the active object is drawn. |
| `Width` | `Double` | read/write | Returns the width of the referenced object. |
| `DashGapCount` | `Long` | read-only | For geometry 2d styles, returns the number of dashes and gaps in the dash definition.  For HatchPatternStyle and LinearStyle objects, returns the DashGap count. |
| `DashType` | `String` | read/write | Sets and returns the named dash type to use in the referenced LinearStyle object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetDashGap(nCount As Long, dDashGap As SAFEARRAY(Double)*, fAutoPhase As Boolean)` | `void` | Defines the dash and gap characteristics of a linear element. |
| `GetDashGap([out] pnCount As Long*, [out] dDashGap As SAFEARRAY(Double)*, [out] pfAutoPhase As Boolean*)` | `void` | Returns the dash and gap characteristics of the referenced style object. |
