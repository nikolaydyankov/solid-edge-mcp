<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BSplineCurve3D

## BSplineCurve3D

*dispinterface* · `{4A3D52D6-D365-442E-8CBC-0F42172037B8}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `StartpointEndCondition` | [Sketch3DCurveEndConditionConstants](enums.md#sketch3dcurveendconditionconstants) | read/write |  |
| `EndpointEndCondition` | [Sketch3DCurveEndConditionConstants](enums.md#sketch3dcurveendconditionconstants) | read/write |  |
| `StartpointMagnitude` | `Double` | read/write |  |
| `EndpointMagnitude` | `Double` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
| `GetKeypointPosition(KeypointType As Sketch3DKeypointType, [in,out] KeyPointPosition As SAFEARRAY(Double)*)` | `void` |  |
| `GetKeyPoint(index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As Sketch3DKeypointType*)` | `void` |  |
| `AddKeypoint(index As Long, x As Double, y As Double, z As Double)` | `void` |  |
| `RemoveKeypoint(index As Long)` | `void` |  |
| `GetData([out] NumberOfPoles As Long*, [out] ppPolesSafeArray As SAFEARRAY(Double)*, [out] ppKnotsSafeArray As SAFEARRAY(Double)*, [out] Rational As Long*, [out] ppWeightsSafeArray As SAFEARRAY(Double)*, [out] Degree As Long*, [out] Form As Byte*, [out] Scope As Byte*)` | `void` |  |
| `SetKeyPoint(index As Long, x As Double, y As Double, z As Double)` | `void` |  |
