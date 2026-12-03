<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / TableStyle

## TableStyle

*dispinterface* · `{DBF79D2D-2501-498C-A16A-C05DF0CD4D38}`

Consists of a group of parameters that control the format and presentation characteristics of Tables.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `TitleTextStyle` | `String` | read/write | Text style for title rows. |
| `HeaderTextStyle` | `String` | read/write | Text style for header rows. |
| `DataTextStyle` | `String` | read/write | Text style for data rows. |
| `LineColor(lineType As TableStyleLineTypeConstants)` | `Long` | read/write | Line color. |
| `LineDashType(lineType As TableStyleLineTypeConstants)` | `String` | read/write | Line dash style type. |
| `LineWidth(lineType As TableStyleLineTypeConstants)` | `Double` | read/write | Line width. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

