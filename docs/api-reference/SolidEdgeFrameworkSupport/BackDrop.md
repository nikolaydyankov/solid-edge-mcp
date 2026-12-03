<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / BackDrop

## BackDrop

*dispinterface* · `{0AD0E8A3-9CF6-11CE-8D65-08003601BB4E}`

Displays graphics in a Window or SheetWindow that serves as a context backdrop for working in paper space.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `MarginColor` | `Long` | read/write | Sets and returns the color of the margin of the referenced BackDrop object when the MarginDisplay property is True. |
| `MarginDisplay` | `Boolean` | read/write | Specifies whether or not the margin of the referenced BackDrop object is displayed in the window. |
| `GridColor` | `Long` | read/write | Sets and returns the color of the grid for the referenced BackDrop object when the GridDisplay property is True. |
| `GridType` | [GridTypeConstants](enums.md#gridtypeconstants) | read/write | Sets and returns the type of the grid. |
| `DynamicGridSpacing` | [DynamicGridSpacingConstants](enums.md#dynamicgridspacingconstants) | read/write | Sets and returns the spacing definition for a dynamic grid. |
| `StaticGridSpacing` | `Double` | read/write | Sets and returns the spacing of a static grid for the referenced BackDrop object. |
| `GridDisplay` | `Boolean` | read/write | Specifies whether or not the grid of the referenced BackDrop object is to be displayed. |
| `UseCustomSheetColor` | `Boolean` | read/write | Determines if a custom sheet color is to be used in the window as a backdrop color. |
| `CustomSheetColor` | `Long` | read/write | Sets and returns the color of the sheet when the UseCustomSheetColor property is True. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

