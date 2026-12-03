<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SheetMetalSensors

## SheetMetalSensors

*dispinterface* · `{ACDAC91E-C5F0-11D3-A98B-00C04F79B2B4}`

Represents a collection of sensors on a SheetMetalDocument.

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
| `AddSheetMetalCheckerSensor(LeftFeatureType As SheetMetalSensorFeatureTypeConstants, RightFeatureType As SheetMetalSensorFeatureTypeConstants, Name As String, Description As String, Threshold As Double, UpdateMechanism As SensorUpdateMechanismConstants, [Element As Variant*])` | `Object` | Adds a Sheet Metal checker sensor. |
| `AddSurfaceAreaSensor(iSensorType As SurfaceAreaSensorAreaTypeConstants, iSelectionType As SurfaceAreaSensorSelectionTypeConstants, Name As String, Description As String, LowerRange As Double, UpperRange As Double, MinimumThreshold As Double, MaximumThreshold As Double, Operator As SensorOperatorConstants, DisplayType As SensorDisplayTypeConstants, UpdateMechanism As SensorUpdateMechanismConstants, Element As Variant*)` | `Object` | Adds a surface area sensor to the sensors collection. |
