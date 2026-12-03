<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ModelWeld

## ModelWeld

*dispinterface* · `{128DAD0A-94A6-11D4-A517-0004AC9695CB}`

Represents an occurrence of a Weld feature.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `BottomNote1` | `String` | read-only | Sets and returns the Bottom Note 1 text for the referenced object. |
| `BottomNote2` | `String` | read-only | Sets and returns the Bottom Note 2 text for the referenced object. |
| `BottomNote3` | `String` | read-only | Sets and returns the Bottom Note 3 text for the referenced object. |
| `BottomNoteZ` | `String` | read-only | Sets and returns the Bottom Note Z text for the referenced object. |
| `BottomTreatmentType` | [DimWeldTreatmentTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtreatmenttypeconstants) | read-only | Sets and returns the treatment display style to use for the bottom treatment portion of the referenced object. |
| `BottomType` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read-only | Sets and returns the bottom type for the referenced object. |
| `CenterType` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read-only | Sets and returns the center type for the referenced object. |
| `CrossSectionArea` | `Double` | read-only | Returns the cross-sectional area of the referenced ModelWeld object. |
| `DashLine` | [DimWeldDashLineTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimwelddashlinetypeconstants) | read-only | Sets and returns the relative position of the dash lines for the referenced weld symbol object. |
| `Length` | `Double` | read-only | Specifies the length of the referenced object. |
| `OffsetTopBottom` | `Boolean` | read-only | Specifies whether the top and bottom weld types are offset or aligned. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Symmetrical` | `Boolean` | read-only | Specifies whether or not the referenced object is symmetrical. |
| `Tail` | [DimWeldTailTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtailtypeconstants) | read-only | Specifies whether the less than symbol appears at the end of the breaklline. |
| `TailNote` | `String` | read-only | Sets and returns the tail note text. |
| `TailNote2` | `String` | read-only | Sets and returns the tail note text for the referenced ModelWeld object. |
| `TopNote1` | `String` | read-only | Sets and returns the Top Note 1 text. |
| `TopNote2` | `String` | read-only | Sets and returns the Top Note 2 text. |
| `TopNote3` | `String` | read-only | Sets and returns the Top Note 3 text. |
| `TopNoteZ` | `String` | read-only | Sets and returns the Top Note Z text. |
| `TopTreatmentType` | [DimWeldTreatmentTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtreatmenttypeconstants) | read-only | Sets and returns the display style to use for the top treatment portion of the referenced object. |
| `TopType` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read-only | Sets and returns the top type for the referenced object. |
| `WeldAllAround` | `Boolean` | read-only | Specifies whether or not the 'weld all around' display style is included in the referenced object. |
| `WeldInField` | `Boolean` | read-only | Specifies whether or not the 'weld in field' display style is included in the referenced object. |
| `ZSymbol` | `Boolean` | read-only | Specifies whether or not the Z weld symbol modifier is included in the referenced object. |
| `WeldLabelImport` *(hidden)* | [DimWeldLabelImportConstants](enums.md#dimweldlabelimportconstants) | read-only | Specifies the import status of the referenced object. |
| `WeldBeadWeldmentType` | [DimWeldBeadWeldmentTypeConstants](enums.md#dimweldbeadweldmenttypeconstants) | read-only | Specifies the weldment type of the referenced weld bead. |
| `WeldBeadWeldmentShape` | [DimWeldBeadWeldmentShapeConstants](enums.md#dimweldbeadweldmentshapeconstants) | read-only | Specifies the weldment shape of the referenced weld bead. |
| `WeldBeadWeldType` | [DimWeldBeadWeldTypeConstants](enums.md#dimweldbeadweldtypeconstants) | read-only | Specifies the weld type of the referenced weld bead. |
| `WeldBeadWeldStandard` | [DimWeldBeadWeldStandardConstants](enums.md#dimweldbeadweldstandardconstants) | read-only | Specifies the weld standard of the referenced weld bead. |
| `WeldBeadWeldImport` | [DimWeldBeadWeldImportConstants](enums.md#dimweldbeadweldimportconstants) | read-only | Specifies the weld import status of the referenced weld bead. |
| `TopTypeCompound` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read-only | Returns the top weld compound symbol type of the referenced ModelWeld object. |
| `BottomTypeCompound` | [DimWeldTypeConstants](../SolidEdgeFrameworkSupport/enums.md#dimweldtypeconstants) | read-only | Returns the bottom weld compound symbol type of the referenced ModelWeld object. |
| `TopNoteCSize` | `String` | read-only | Returns the top note compound size of the referenced ModelWeld object. |
| `BottomNoteCSize` | `String` | read-only | Returns the bottom note compound size of the referenced ModelWeld object. |
| `TopNoteAngle` | `String` | read-only | Returns the top note angle of the referenced ModelWeld object. |
| `BottomNoteAngle` | `String` | read-only | Returns the bottom note angle of the referenced ModelWeld object. |
| `TopNoteDepth` | `String` | read-only | Returns the top note depth of the referenced ModelWeld object. |
| `BottomNoteDepth` | `String` | read-only | Returns the bottom note depth of the referenced ModelWeld object. |
| `TopPosOffset` | `Int` | read-only | Returns the top position offset of the referenced ModelWeld object. |
| `BottomPosOffset` | `Int` | read-only | Returns the bottom position offset of the referenced ModelWeld object. |
| `WeldInFieldFlagDirection` | [WeldSymbolFlagDirectionConstants](../SolidEdgeFrameworkSupport/enums.md#weldsymbolflagdirectionconstants) | read-only | Gets the direction the field side flag is facing. |

