<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Sensor

## Sensor

*dispinterface* · `{EFC0D740-ACBF-11D3-B960-0004AC969177}`

Represents an occurrence of a Sensor feature in an Assembly document, a Part document, or a Sheet Metal document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `SensorType` | [SensorTypeConstants](enums.md#sensortypeconstants) | read-only | Returns the sensor type of the referenced Sensor object. |
| `Status` | [SensorStatusConstants](enums.md#sensorstatusconstants) | read-only | Returns the status of the specified object. |
| `IsInRange` | `Boolean` | read-only | Returns whether the current value of the referenced Sensor object is within the specified range. |
| `CurrentValue` | `Double` | read-only | Returns the current value of the referenced Sensor object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Description` | `String` | read/write | Returns a user-specified description of the referenced object. |
| `LowerRange` | `Double` | read/write | Sets and returns the lower range of the referenced Sensor object. |
| `UpperRange` | `Double` | read/write | Sets and returns the upper range of the referenced Sensor object. |
| `Operator` | [SensorOperatorConstants](enums.md#sensoroperatorconstants) | read/write | Sets and returns the logical operator of the referenced Sensor object. |
| `MinimumThreshold` | `Double` | read/write | Sets and returns the minimum threshold of the referenced Sensor object. |
| `MaximumThreshold` | `Double` | read/write | Sets and returns the maximum threshold of the referenced Sensor object. |
| `DisplayType` | [SensorDisplayTypeConstants](enums.md#sensordisplaytypeconstants) | read/write | Sets and returns the display type of the referenced Sensor object. |
| `UpdateMechanism` | [SensorUpdateMechanismConstants](enums.md#sensorupdatemechanismconstants) | read/write | Sets and returns the update mechanism of the referenced Sensor object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Update()` | `void` | Updates the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
