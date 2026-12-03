<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BendTable

## BendTable

*dispinterface* · `{879CE698-C183-4994-A283-F541A42DF9F3}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `ColumnCount` | `Long` | read-only |  |
| `ColumnId(index As Long)` | `Long` | read-only |  |
| `BendCount` | `Long` | read-only |  |
| `BendFaces(index As Long)` | `Object` | read-only |  |
| `BendTableEvents` | [BendTableEvents*](../SolidEdgeFramework/BendTableEvents.md) | read-only | Returns the BendTabeEvents object for the referenced BendTable object. |
| `IncludeLoftedFlangeBendLines` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddColumn(ColumnName As String, ColumnType As PropertyTypeConstants)` | `Long` |  |
| `DeleteColumn(ColumnId As Long)` | `void` |  |
| `GetColumnData(ColumnId As Long, [out] ColumnName As String*, [out] ColumnWidth As Double*, [out] ColumnType As PropertyTypeConstants*, [out] ColumnTextAlignment As TextHorizontalAlignmentConstants*)` | `void` |  |
| `SetColumnData(ColumnId As Long, ColumnName As String, ColumnWidth As Double, ColumnTextAlignment As TextHorizontalAlignmentConstants)` | `void` |  |
| `GetBendData(index As Long, [out] featureName As String*, [out] BendRadius As Double*, [out] BendAngle As Double*, [out] BendDirection As BendDirectionConstants*)` | `void` |  |
| `GetBendDataEx(index As Long, [out] featureName As String*, [out] BendRadius As Double*, [out] BendAngle As Double*, [out] BendDirection As BendDirectionConstants*, [out] BendIncludeAngle As Double*)` | `void` |  |
| `ChangeBendSequence(OldIndex As Long, NewIndex As Long)` | `void` |  |
| `GetBendUserData(index As Long, ColumnId As Long)` | `Variant` |  |
| `SetBendUserData(index As Long, ColumnId As Long, Value As Variant)` | `void` |  |
| `GetColumnDataOptions(ColumnId As Long, [out] DisplayEntry As Variant*, [out] EditableList As Boolean*, [out] NumberOfEntries As Long*, [in,out] EntryData As SAFEARRAY(Variant)*)` | `void` | Returns the current value and list pulldown entries for a user-defined column |
| `SetColumnDataOptions(ColumnId As Long, DisplayEntry As Variant, EditableList As Boolean, NumberOfEntries As Long, [in,out] EntryData As SAFEARRAY(Variant)*)` | `void` | Sets the current value and list pulldown entries for a user-defined column |
| `GetBendCalculationMethodAndValue(index As Long, [out] BendCalculationMethod As BendCalculationMethodConstants*, [out] Value As Double*)` | `void` |  |
