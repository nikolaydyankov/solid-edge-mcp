<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SketchBlockLabelOccurrence

## SketchBlockLabelOccurrence

*dispinterface* · `{91F00328-101C-428B-A695-9D157B50849D}`

Represents an occurrence of a block label in a block occurrence

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read-only | Block Label name |
| `Value` | `String` | read/write | Value of Label Occurrence |
| `Description` | `String` | read-only | Description of Block Label |
| `Angle` | `Double` | read/write | Angle of text in radians |
| `Prompt` | `Boolean` | read-only | Whether or not user should be prompted for label value on creation of block occurrence |
| `OriginLocation` | [BlockLabelOriginLocationConstants](enums.md#blocklabeloriginlocationconstants) | read/write | Specifies the location of the origin with respect to the label text |
| `VisibleInOccurrence` | `Boolean` | read-only | Whether or not a label displays in the context of a block occurrence |
| `Global` | `Boolean` | read-only | Whether or not a label has the same value in all block occurrences |
| `PositionLocked` | `Boolean` | read-only | Whether or not the label origin can be changed in the context of a block occurrence |
| `Style` | [DimStyle*](../SolidEdgeFrameworkSupport/DimStyle.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `DisplayedText` | `String` | read-only | Returns the displayed text. |
| `BlockLabel` | [SketchBlockLabel*](SketchBlockLabel.md) | read-only | Returns the Block Label associated with this label occurrence |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetOrigin(x As Double, y As Double)` | `void` | Sets origin of label in coordinates of the block view |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Gets origin of label in coordinates of the block view |
