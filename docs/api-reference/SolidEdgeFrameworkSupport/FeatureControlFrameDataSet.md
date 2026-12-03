<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / FeatureControlFrameDataSet

## FeatureControlFrameDataSet

*dispinterface* · `{B3CEC7E1-34A4-11CF-848F-080036373002}`

A collection of predefined Feature Control Frame property settings.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `BoxAlignment` | `Boolean` | read/write | Sets and returns the status of the alignment of a feature control frame.  	 Note: This is a multi-level feature control option. if it's set true value, all first and second box would align and text move to the center of box. |
| `CompositeFrame` *(hidden)* | `Boolean` | read/write | Sets and returns the status of the datum information section of a feature control frame. |
| `FCFAllAround` | `Boolean` | read/write | Specifies whether or not an all around symbol is to be applied to the Leader of the referenced object. |
| `PrimaryFrame` | `String` | read/write | Sets and returns the primary frame text. |
| `SecondaryFrame` | `String` | read/write | Sets and returns the secondary frame text for the referenced FeatureControlFrame object. |
| `ProjectedToleranceFrame` *(hidden)* | `String` | read/write | Sets and returns the projected tolerance frame. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `FCFAllOver` | `Boolean` | read/write | Specifies whether or not an all over symbol is to be applied to the Leader of the referenced object. |
| `TertiaryFrame` | `String` | read/write | Sets and returns the tertiary frame text. |
| `QuaternaryFrame` | `String` | read/write | Sets and returns the quaternary frame text. |
| `CompositePrimaryAndSecondaryText` | `Boolean` | read/write | Sets and returns the composite status of primary and secondary text. |
| `CompositeSecondaryAndTertiaryText` | `Boolean` | read/write | Sets and returns the composite status of secondary and tertiary text. |
| `CompositeTertiaryAndQuaternaryText` | `Boolean` | read/write | Sets and returns the composite status of tertiary and quaternary text. |
| `FCFSubscript` | `String` | read/write | Sets and returns the subscript text. |
| `FCFSuperscript` | `String` | read/write | Sets and returns the superscript text. |
| `FCFSuffix1` | `String` | read/write | Sets and returns the suffix 1 text. |
| `FCFSuffix2` | `String` | read/write | Sets and returns the suffix 2 text. |
| `FCFSuffix3` | `String` | read/write | Sets and returns the suffix 3 text. |
| `FCFSuffix4` | `String` | read/write | Sets and returns the suffix 4 text. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

