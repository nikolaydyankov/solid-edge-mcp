<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMConstrainedJoint

## IDDMConstrainedJoint

*dispinterface* · `{AE1C6E48-43D6-11D5-BFB4-009027DFCC3E}`

IDDMConstrainedJoint Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `name` | `String` | read/write | property Name |
| `type` | [DDMElementType](enums.md#ddmelementtype) | read-only | property Type |
| `id` | `Long` | read-only | property ID |
| `Suppressed` | `Long` | read/write | property Suppressed |
| `Valid` | `Long` | read-only | property Valid |
| `partI` | `Object` | read/write | property PartI |
| `partJ` | `Object` | read/write | property PartJ |
| `IDI` | `Long` | read-only | property IDI |
| `IDJ` | `Long` | read-only | property IDJ |
| `GeneratesReactionLoads` | `Long` | read-only | method GeneratesReactionLoads |
| `PartIDI` | `Long` | read-only | property PartIDI |
| `PartIDJ` | `Long` | read-only | property PartIDJ |
| `Motions` | `Object` | read-only | property Motions |
| `Friction` | `Object` | read-only | property Friction |
| `Location` | `Object` | read-only | property Location |
| `OrientationI` | `Object` | read-only | property OrientationI |
| `OrientationJ` | `Object` | read-only | property OrientationJ |
| `JointType` | [DDMJointType](enums.md#ddmjointtype) | read-only | property JointType |
| `LocationJ` | `Object` | read-only | property LocationJ |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetLoadData(position1 As SAFEARRAY(Double)*, load1 As SAFEARRAY(Double)*, torque1 As SAFEARRAY(Double)*, bName1 As String*, position2 As SAFEARRAY(Double)*, load2 As SAFEARRAY(Double)*, torque2 As SAFEARRAY(Double)*, bName2 As String*, result As Int*, frame As Int)` | `void` | method GetLoadData |
| `GetBearingSurfaces(surfaces1 As SAFEARRAY(String)*, surfaces2 As SAFEARRAY(String)*)` | `void` | method GetBearingSurfaces |
| `GetBearingSurfacePtrs(surfaces1 As Variant*, surfaces2 As Variant*)` | `void` | method GetBearingSurfacePtrs |
| `Explode()` | `void` | method Explode |
