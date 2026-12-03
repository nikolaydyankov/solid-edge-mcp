<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MeasureVariable

## MeasureVariable

*dispinterface* · `{3702D2D4-FA29-4A2D-B71D-9E1CC8A6E341}`

Measure variable object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `MeasureType` | [MeasureVariableTypeConstants](enums.md#measurevariabletypeconstants) | read-only | Returns the Measure variable type. |
| `ValueType` | [MeasureVariableValueConstants](enums.md#measurevariablevalueconstants) | read-only | Returns the Measure variable value type. |
| `Value` | `Double` | read/write | Returns the Measure variable value. |
| `Name` | `String` | read/write | Returns measure variable name |
| `UnitsType` | `Int` | read/write | Returns measure variable units type |
| `Properties` | `Int` | read/write | Returns measure variable properties |
| `Formula` | `String` | read/write | Returns measure variable formula |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Returns variable type of measure variable |
| `VariableTableName` | `String` | read/write | Returns variable table name for measure variable |
| `Expose` | `Long` | read/write | Boolean method to expose measure variable |
| `ExposeName` | `String` | read/write | Returns expose name for measure variable |
| `DisplayName` | `String` | read-only | Returns display name for measure variable |
| `SystemName` | `String` | read-only | Returns system name for measure variable |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetGeometries([out] Geom1 As Object*, [out] Geom2 As Object*, [[out] Geom3 As Variant*])` | `void` | Returns the Measure variable input geometries. |
| `Delete()` | `void` | Deletes the Measure variable object. |
| `SetRange(LowValue As String, Condition As Int, HighValue As String)` | `void` | Sets range for measure variable |
| `GetRange([out] LowValue As String*, [out] Condition As Int*, [out] HighValue As String*)` | `void` | Returns range for measure variable |
| `SetValue(Value As String)` | `void` | Sets measure variable value |
| `GetValue([out] Value As String*)` | `void` | Returns measure variable value |
