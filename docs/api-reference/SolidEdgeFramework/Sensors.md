<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Sensors

## Sensors

*dispinterface* · `{C1F9AE38-ACC2-11D3-B960-0004AC969177}`

A collection of Sensor objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Int` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `AddVariableSensor(variable As Object, Name As String, Description As String, LowerRange As Double, UpperRange As Double, MinimumThreshold As Double, MaximumThreshold As Double, Operator As SensorOperatorConstants, DisplayType As SensorDisplayTypeConstants, UpdateMechanism As SensorUpdateMechanismConstants)` | `Object` | Adds a variable sensor to the sensors collection. |
| `AddMinimumDistanceSensor(Element1 As Object, Element2 As Object, Name As String, Description As String, LowerRange As Double, UpperRange As Double, MinimumThreshold As Double, MaximumThreshold As Double, Operator As SensorOperatorConstants, DisplayType As SensorDisplayTypeConstants, UpdateMechanism As SensorUpdateMechanismConstants)` | `Object` | Adds a minimum distance sensor to the sensors collection. |
| `AddSurfaceAreaSensor(iSensorType As SurfaceAreaSensorAreaTypeConstants, iSelectionType As SurfaceAreaSensorSelectionTypeConstants, Name As String, Description As String, LowerRange As Double, UpperRange As Double, MinimumThreshold As Double, MaximumThreshold As Double, Operator As SensorOperatorConstants, DisplayType As SensorDisplayTypeConstants, UpdateMechanism As SensorUpdateMechanismConstants, Element As Variant*)` | `Object` | Adds a surface area sensor to the sensors collection. |
