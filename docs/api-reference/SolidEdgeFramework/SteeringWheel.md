<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SteeringWheel

## SteeringWheel

*dispinterface* · `{16E4BCE4-2D7A-46B7-AC91-941D1125897A}`

Automation object for the Steering Wheel used in Sync Edit commands

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOrigin([out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*)` | `void` | Get the origin of the Steering Wheel |
| `SetOrigin(OriginX As Double, OriginY As Double, OriginZ As Double)` | `void` | Set the origin of the Steering Wheel |
| `GetOriginAndAxis(AxisType As seSteeringWheelConstants, [out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*, [out] AxisXComponent As Double*, [out] AxisYComponent As Double*, [out] AxisZComponent As Double*)` | `void` | Get the origin and specified axes of the Steering Wheel |
| `Align(AxisType As seSteeringWheelConstants, AxisXComponent As Double, AxisYComponent As Double, AxisZComponent As Double)` | `void` | Position Steering Wheel at a given origin and along a given axis |
| `AlignAlongLinerElement(AxisType As seSteeringWheelConstants, LinearElementToAlignWith As Object)` | `void` | Align Steering Wheel along a given liner elemnt |
