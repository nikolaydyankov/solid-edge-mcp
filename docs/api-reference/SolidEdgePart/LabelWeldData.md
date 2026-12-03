<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / LabelWeldData

## LabelWeldData

*dispinterface* · `{6CB76DD3-4117-4FFD-B4EB-C2BBD10CF413}`

Represents an occurrence of weld symbology data.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ZSymbol` | `Boolean` | read/write | Specifies whether or not the Z weld symbol modifier is included in the referenced object. |
| `Tail` | [DimWeldTailTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtailtypeconstants) | read/write | Specifies whether the less than symbol appears at the end of the breaklline. |
| `DashLine` | [DimWeldDashLineTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimwelddashlinetypeconstants) | read/write | Sets and returns the relative position of the dash lines for the referenced weld symbol object. |
| `WeldInField` | `Boolean` | read/write | Specifies whether or not the 'weld in field' display style is included in the referenced object. |
| `OffsetTopBottom` | `Boolean` | read/write | Specifies whether the top and bottom weld types are offset or aligned. |
| `WeldAllAround` | `Boolean` | read/write | Specifies whether or not the 'weld all around' display style is included in the referenced object. |
| `Symmetrical` | `Boolean` | read/write | Specifies whether or not the referenced object is symmetrical. |
| `TopNote1` | `String` | read/write | Sets and returns the Top Note 1 text. |
| `TopNote2` | `String` | read/write | Sets and returns the Top Note 2 text. |
| `TopTreatmentType` | [DimWeldTreatmentTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtreatmenttypeconstants) | read/write | Sets and returns the display style to use for the top treatment portion of the referenced object. |
| `TopType` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read/write | Sets and returns the top type for the referenced object. |
| `TopNote3` | `String` | read/write | Sets and returns the Top Note 3 text. |
| `TopNoteZ` | `String` | read/write | Sets and returns the Top Note Z text. |
| `TailNote` | `String` | read/write | Sets and returns the tail note text. |
| `BottomNote1` | `String` | read/write | Sets and returns the Bottom Note 1 text for the referenced object. |
| `BottomNote2` | `String` | read/write | Sets and returns the Bottom Note 2 text for the referenced object. |
| `BottomTreatmentType` | [DimWeldTreatmentTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtreatmenttypeconstants) | read/write | Sets and returns the treatment display style to use for the bottom treatment portion of the referenced object. |
| `BottomType` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read/write | Sets and returns the bottom type for the referenced object. |
| `BottomNote3` | `String` | read/write | Sets and returns the Bottom Note 3 text for the referenced object. |
| `BottomNoteZ` | `String` | read/write | Sets and returns the Bottom Note Z text for the referenced object. |
| `TopTypeCompound` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read/write | Sets and returns the bottom type for the referenced object. |
| `BottomTypeCompound` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read/write | Sets and returns the top type compound for the referenced object. |
| `CenterType` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read/write | Sets and returns the bottom type compound for the referenced object. |
| `CrossSectionArea` | `Double` | read/write |  |
| `TailNote2` | `String` | read/write |  |
| `TopNoteCSize` | `String` | read/write |  |
| `BottomNoteCSize` | `String` | read/write |  |
| `TopNoteAngle` | `String` | read/write |  |
| `BottomNoteAngle` | `String` | read/write |  |
| `TopNoteDepth` | `String` | read/write |  |
| `BottomNoteDepth` | `String` | read/write |  |
| `TopPosOffset` | `Int` | read/write |  |
| `BottomPosOffset` | `Int` | read/write |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

