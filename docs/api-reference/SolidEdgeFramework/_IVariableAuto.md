<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / _IVariableAuto

## _IVariableAuto

*interface* · hidden · `{67B667C1-5BE3-11CF-BD3B-0800368A1102}`

Associates a name with a numeric value.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `UnitsType` | `Int` | read/write | Returns the unit type of the referenced Variable object. |
| `Value` | `Double` | read/write | Returns the name of the application, the value of a dimension, the value of a custom property, or the value of a variable. |
| `Properties` | `Int` | read/write | Sets and returns the variable properties. |
| `Formula` | `String` | read/write | Sets and returns the formula of the referenced Variable object. |
| `Type` | [ObjectType](enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `VariableTableName` | `String` | read/write | Returns the name of the referenced object. |
| `Expose` | `Long` | read/write |  |
| `ExposeName` | `String` | read/write |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `IsSuppressVariable` | `Boolean` | read-only |  |
| `IsReadOnly` | `Boolean` | read-only | Returns whether the variable is read only. |
| `VariableType` | [seVariableTypeConstants](enums.md#sevariabletypeconstants) | read-only | Returns type of variable as seen in variable table. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetRange(LowValue As String, Condition As Int, HighValue As String)` | `void` | Sets the range of the referenced Variable object. |
| `GetRange([out] LowValue As String*, [out] Condition As Int*, [out] HighValue As String*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `SetRangeEx(LowValue As String, LowLimitVarName As String, HighValue As String, HighLimitVarName As String, Condition As Int, bSkipSettingInitialValue As Long)` | `void` |  |
| `SetValue(Value As String)` | `void` | Sets the value of the referenced variable. |
| `GetValue([out] Value As String*)` | `void` | Returns the value of the referenced variable. |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetValueOutOfRange()` | `Double` |  |
| `GetDiscreteValues([out] DiscreteValues As SAFEARRAY(Double)*)` | `void` |  |
| `SetDiscreteValues(DiscreteValues As SAFEARRAY(Double)*)` | `void` |  |
| `AddDiscreteValue(DiscreteValue As Double)` | `void` |  |
| `RemoveDiscreteValue(DiscreteValue As Double)` | `void` |  |
| `ClearLimitsOrDiscreteValues()` | `void` |  |
| `AddDiscreteVariables(DiscreteVariables As SAFEARRAY(String)*)` | `void` |  |
| `GetDiscreteVariables([out] DiscreteVariables As Variant*, [out] numDiscreteVariables As Int*)` | `void` |  |
| `RemoveDiscreteVariables(DiscreteVariables As SAFEARRAY(String)*)` | `void` |  |
| `GetComment()` | `String` |  |
| `SetComment(Comment As String)` | `void` |  |
| `HasExternalLink([out] bLinked As Boolean*)` | `void` |  |
| `IsExternalLinkFrozen([out] bFrozen As Boolean*)` | `void` |  |
| `GetExternalLinkInfo([out] SourceVariableName As String*, [out] SourceDocumenetName As String*)` | `void` |  |
| `FreezeExternalLink()` | `void` |  |
| `ThawExternalLink()` | `void` |  |
| `BreakExternalLink()` | `void` |  |
| `GetValueRangeHighValue([out] pdHighValue As Double*)` | `void` | Sets and returns high value from value range of variable object. |
| `SetValueRangeHighValue(dHighValue As Double)` | `void` | Sets and returns high value from value range of variable object. |
| `GetValueRangeLowValue([out] pdHighValue As Double*)` | `void` | Sets and returns low value from value range of variable object. |
| `SetValueRangeLowValue(dHighValue As Double)` | `void` | Sets and returns low value from value range of variable object. |
| `SetValueRangeValues(LowValue As Double, Condition As Int, HighValue As Double)` | `void` | Sets and returns value range of variable object. |
| `GetValueRangeValues([out] LowValue As Double*, [out] Condition As Int*, [out] HighValue As Double*)` | `void` | Sets and returns value range of variable object. |
| `GetValueDiscreteValues([out] DiscreteValues As SAFEARRAY(Double)*)` | `void` | Sets and returns discrete values on variable object as double. |
| `SetValueDiscreteValues(DiscreteValues As SAFEARRAY(Double)*)` | `void` | Sets and returns discrete values on variable object as double. |
| `GetValueEx([out] pdValue As Double*, seUnitsType As seUnitsTypeConstants)` | `void` | Sets and returns variable value in document units or database units as double. |
| `SetValueEx(dValue As Double, seUnitsType As seUnitsTypeConstants)` | `void` | Sets and returns variable value in document units or database units as double. |
| `GetRangeEx([out] LowValue As String*, [out] LowLimitVarName As String*, [out] HighValue As String*, [out] HighLimitVarName As String*, [out] Condition As Int*)` | `void` |  |
| `HasVariableLimit([out] bVariableLimit As Boolean*, [out] LimitValue As VariableLimitValueConstant*)` | `void` | Returns whether the user has set a variable limit using the Variable Table editor. |
