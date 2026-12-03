<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / WeldSymbolDataSet

## WeldSymbolDataSet

*dispinterface* · `{B3CEC7E7-34A4-11CF-848F-080036373002}`

A collection of predefined Weld Symbol property settings.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ZSymbol` | `Boolean` | read/write | Specifies whether or not the Z weld symbol modifier is included in the referenced object. |
| `Tail` | [DimWeldTailTypeConstants](enums.md#dimweldtailtypeconstants) | read/write | Specifies whether the less than symbol appears at the end of the breaklline. |
| `DashLine` | [DimWeldDashLineTypeConstants](enums.md#dimwelddashlinetypeconstants) | read/write | Sets and returns the relative position of the dash lines for the referenced weld symbol object. |
| `WeldInField` | `Boolean` | read/write | Specifies whether or not the 'weld in field' display style is included in the referenced object. |
| `OffsetTopBottom` | `Boolean` | read/write | Specifies whether the top and bottom weld types are offset or aligned. |
| `WeldAllAround` | `Boolean` | read/write | Specifies whether or not the 'weld all around' display style is included in the referenced object. |
| `Symmetrical` | `Boolean` | read/write | Specifies whether or not the referenced object is symmetrical. |
| `TopNote1` | `String` | read/write | Sets and returns the Top Note 1 text. |
| `TopNote2` | `String` | read/write | Sets and returns the Top Note 2 text. |
| `TopTreatmentType` | [DimWeldTreatmentTypeConstants](enums.md#dimweldtreatmenttypeconstants) | read/write | Sets and returns the display style to use for the top treatment portion of the referenced object. |
| `TopType` | [DimWeldTypeConstants](enums.md#dimweldtypeconstants) | read/write | Sets and returns the top type for the referenced object. |
| `TopNote3` | `String` | read/write | Sets and returns the Top Note 3 text. |
| `TopNoteZ` | `String` | read/write | Sets and returns the Top Note Z text. |
| `TailNote` | `String` | read/write | Sets and returns the tail note text. |
| `BottomNote1` | `String` | read/write | Sets and returns the Bottom Note 1 text for the referenced object. |
| `BottomNote2` | `String` | read/write | Sets and returns the Bottom Note 2 text for the referenced object. |
| `BottomTreatmentType` | [DimWeldTreatmentTypeConstants](enums.md#dimweldtreatmenttypeconstants) | read/write | Sets and returns the treatment display style to use for the bottom treatment portion of the referenced object. |
| `BottomType` | [DimWeldTypeConstants](enums.md#dimweldtypeconstants) | read/write | Sets and returns the bottom type for the referenced object. |
| `BottomNote3` | `String` | read/write | Sets and returns the Bottom Note 3 text for the referenced object. |
| `BottomNoteZ` | `String` | read/write | Sets and returns the Bottom Note Z text for the referenced object. |
| `TopWeldModifier` | [DimWeldModifierConstants](enums.md#dimweldmodifierconstants) | read/write | Sets and returns the top weld modifier for the referenced object. |
| `BottomWeldModifier` | [DimWeldModifierConstants](enums.md#dimweldmodifierconstants) | read/write | Sets and returns the bottom weld modifier for the referenced object. |

