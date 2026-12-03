<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeLoad

## GenerativeLoad

*dispinterface* · `{671B54C4-9C49-4F16-A3AE-DCCAB5341B78}`

Generative Design load object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `IsValid` | `Boolean` | read-only | Returns true if the load is valid. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Flip` | `Boolean` | read/write | Flips the direction of the load. |
| `Suppress` | `Boolean` | read/write | Whether or not the load is suppressed from participating in the study. |
| `MaterialOffset` | `Double` | read/write | The amount of material to preserve around the load geometries. |
| `Color` | `Long` | read/write | The color used to display the load. |
| `Visible` | `Boolean` | read/write | Whether or not the load is displayed. |
| `LoadType` | [GenerativeLoadTypeConstants](enums.md#generativeloadtypeconstants) | read-only | The type of the load. For example - Force, Pressure, etc. |
| `GeometryCount` | `Long` | read-only | Returns the number of load geometries. |
| `ForceDirectionType` | [GenerativeDirectionTypeConstants](enums.md#generativedirectiontypeconstants) | read-only | Returns the direction type for a force load. Only applies to Force loads. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `GetGeometries([out] Geometries As SAFEARRAY(Object)*)` | `void` | Returns the geometries that are affected by the load. |
| `SetGeometries(Geometries As SAFEARRAY(Object)*)` | `void` | Sets the geometries that are affected by the load. |
| `SetForceNormalToFace(Magnitude As Double)` | `void` | Sets the force value for a load normal to a face. Only applies to Force loads. |
| `GetForceNormalToFace([out] Magnitude As Double*)` | `void` | Returns the force value for a load normal to a face. Only applies to Force loads. |
| `SetForceAlongVector(Magnitude As Double, DirectionX As Double, DirectionY As Double, DirectionZ As Double)` | `void` | Sets the force value for a load along a vector. Only applies to Force loads. |
| `GetForceAlongVector([out] Magnitude As Double*, [out] DirectionX As Double*, [out] DirectionY As Double*, [out] DirectionZ As Double*)` | `void` | Returns the force value for a load along a vector. Only applies to Force loads. |
| `SetForceByXYZComponents(x As Double, y As Double, z As Double)` | `void` | Sets the force value for a load using X, Y, Z component values. Only applies to Force loads. |
| `GetForceByXYZComponents([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the force value for a load using X, Y, Z component values. Only applies to Force loads. |
| `SetTorque(Magnitude As Double, AxisX As Double, AxisY As Double, AxisZ As Double)` | `void` | Sets the value and axis for a torque load. Only applies to Torque loads. |
| `GetTorque([out] Magnitude As Double*, [out] AxisX As Double*, [out] AxisY As Double*, [out] AxisZ As Double*)` | `void` | Returns the value and axis for a torque load. Only applies to Torque loads. |
| `SetPressure(Pressure As Double)` | `void` | Sets the value for a pressure load. Only applies to Pressure loads. |
| `GetPressure([out] Pressure As Double*)` | `void` | Returns the value for a pressure load. Only applies to Pressure loads. |
| `Duplicate()` | [GenerativeLoad*](GenerativeLoad.md) | Creates a duplicate copy of the Generative Design load. |
