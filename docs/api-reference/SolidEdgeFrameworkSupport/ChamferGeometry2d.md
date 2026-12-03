<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / ChamferGeometry2d

## ChamferGeometry2d

*dispinterface* · `{931F20A0-06AD-11CE-976E-08003601E26D}`

Contains methods and properties for a Line2d object defined as a chamfer.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Angle` | `Double` | read/write | Sets and returns the angular rotation of the referenced object. |
| `SetBackA` | `Double` | read/write | Sets and returns the offset from the end of the first object to which the referenced chamfer connects. |
| `SetBackB` | `Double` | read/write | Sets and returns the offset from the end of the second object to which the referenced chamfer connects. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetConnectedObjects([out] Obj1 As Object*, [out] Obj2 As Object*)` | `void` | Returns both objects connected to the referenced fillet or chamfer. |
| `ModifyByPointAndAngle(x As Double, y As Double, Angle As Double)` | `void` | Modifies the Chamfer object by specifying a point through which it should pass and its angle relative to the first object to which it connects. |
| `ModifyBySetBacks(SetBackA As Double, SetBackB As Double)` | `void` | Modifies the Chamfer object by changing its setbacks relative to the two connected objects. |
