<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SuppressVariable

## SuppressVariable

*dispinterface* · `{8576D504-0C31-467C-AC8E-618679DE103A}`

Returns the suppress variable object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Suppress` | `Boolean` | read/write | Get and Set of the suppress variable object. |
| `Name` | `String` | read/write |  |
| `UnitsType` | `Int` | read/write |  |
| `Value` | `Double` | read/write |  |
| `Properties` | `Int` | read/write |  |
| `Formula` | `String` | read/write |  |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only |  |
| `VariableTableName` | `String` | read/write |  |
| `Expose` | `Long` | read/write |  |
| `ExposeName` | `String` | read/write |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `IsSuppressVariable` | `Boolean` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetFeature()` | `Object` | Returns of the suppress feature object. |
| `Delete()` | `void` | Deletes the Measure variable object. |
| `SetRange(LowValue As String, Condition As Int, HighValue As String)` | `void` |  |
| `GetRange([out] LowValue As String*, [out] Condition As Int*, [out] HighValue As String*)` | `void` |  |
| `SetValue(Value As String)` | `void` |  |
| `GetValue([out] Value As String*)` | `void` |  |
