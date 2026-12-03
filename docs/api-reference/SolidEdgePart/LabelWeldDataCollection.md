<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / LabelWeldDataCollection

## LabelWeldDataCollection

*dispinterface* · `{DF8C9B76-EBE7-11D4-A459-0004AC96A939}`

Represents a collection of LabelWeldData objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [LabelWeldData*](LabelWeldData.md) | The items in a collection. |
| `Add([ZSymbol As Variant], [Tail As Variant], [DashLine As Variant], [WeldInField As Variant], [OffsetTopBottom As Variant], [WeldAllAround As Variant], [Symmetrical As Variant], [TopNote1 As Variant], [TopNote2 As Variant], [TopTreatmentType As Variant], [TopType As Variant], [TopNote3 As Variant], [TopNoteZ As Variant], [TailNote As Variant], [BottomNote1 As Variant], [BottomNote2 As Variant], [BottomTreatmentType As Variant], [BottomType As Variant], [BottomNote3 As Variant], [BottomNoteZ As Variant], [TopTypeCompound As Variant], [BottomTypeCompound As Variant], [CenterType As Variant], [CrossSectionArea As Variant], [TailNote2 As Variant], [TopNoteCSize As Variant], [BottomNoteCSize As Variant], [TopNoteAngle As Variant], [BottomNoteAngle As Variant], [TopNoteDepth As Variant], [BottomNoteDepth As Variant], [TopPosOffset As Variant], [BottomPosOffset As Variant])` | [LabelWeldData*](LabelWeldData.md) | Adds an occurrence of the referenced object. |
