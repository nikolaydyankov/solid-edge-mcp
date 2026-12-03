<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMBushing

## IDDMBushing

*dispinterface* · `{1385EC93-9D9C-11D6-BFEF-009027DFCC3E}`

IDDMBushing Interface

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
| `Location` | `Object` | read-only | property Location |
| `TranslationalStiffness` | `Double` | read/write | property TranslationalStiffness |
| `TranslationalDamping` | `Double` | read/write | property TranslationalDamping |
| `force` | `Double` | read/write | property Force |
| `RotationalStiffness` | `Double` | read/write | property RotationalStiffness |
| `RotationalDamping` | `Double` | read/write | property RotationalDamping |
| `torque` | `Double` | read/write | property Torque |
| `Torsion` | `Long` | read/write | property Torsion |
| `OrientationZ` | `Object` | read-only | property OrientationZ |
| `OrientationX` | `Object` | read-only | property OrientationX |
| `TranslationalStiffnessY` | `Double` | read/write | property TranslationalStiffnessY |
| `TranslationalStiffnessZ` | `Double` | read/write | property TranslationalStiffnessZ |
| `TranslationalDampingY` | `Double` | read/write | property TranslationalDampingY |
| `TranslationalDampingZ` | `Double` | read/write | property TranslationalDampingZ |
| `ForceY` | `Double` | read/write | property ForceY |
| `ForceZ` | `Double` | read/write | property ForceZ |
| `RotationalStiffnessY` | `Double` | read/write | property RotationalStiffnessY |
| `RotationalStiffnessZ` | `Double` | read/write | property RotationalStiffnessZ |
| `RotationalDampingY` | `Double` | read/write | property RotationalDampingY |
| `RotationalDampingZ` | `Double` | read/write | property RotationalDampingZ |
| `TorqueY` | `Double` | read/write | property TorqueY |
| `TorqueZ` | `Double` | read/write | property TorqueZ |
| `IsotropicTranslationalProps` | `Long` | read/write | property IsotropicTranslationalProps |
| `IsotropicRotationalProps` | `Long` | read/write | property IsotropicRotationalProps |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetLoadData(position1 As SAFEARRAY(Double)*, load1 As SAFEARRAY(Double)*, torque1 As SAFEARRAY(Double)*, bName1 As String*, position2 As SAFEARRAY(Double)*, load2 As SAFEARRAY(Double)*, torque2 As SAFEARRAY(Double)*, bName2 As String*, result As Int*, frame As Int)` | `void` | method GetLoadData |
| `GetBearingSurfaces(surfaces1 As SAFEARRAY(String)*, surfaces2 As SAFEARRAY(String)*)` | `void` | method GetBearingSurfaces |
