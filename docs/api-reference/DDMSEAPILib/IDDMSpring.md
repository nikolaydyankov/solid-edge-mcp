<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMSpring

## IDDMSpring

*dispinterface* · `{AE1C6E52-43D6-11D5-BFB4-009027DFCC3E}`

IDDMSpring Interface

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
| `LocationI` | `Object` | read-only | property LocationI |
| `LocationJ` | `Object` | read-only | property LocationJ |
| `Orientation` | `Object` | read-only | property Orientation |
| `LengthIsDerived` | `Long` | read/write | property LengthIsDerived |
| `Length` | `Double` | read/write | property Length |
| `Angle` | `Double` | read/write | property Angle |
| `force` | `Double` | read/write | property Force |
| `Rotational` | `Long` | read/write | property Rotational |
| `Stiffness` | `Double` | read/write | property Stiffness |
| `CoilDiameter` | `Double` | read/write | property CoilDiameter |
| `WireDiameter` | `Double` | read/write | property WireDiameter |
| `NumberOfCoils` | `Long` | read/write | property NumberOfCoils |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetLoadData(position1 As SAFEARRAY(Double)*, load1 As SAFEARRAY(Double)*, torque1 As SAFEARRAY(Double)*, bName1 As String*, position2 As SAFEARRAY(Double)*, load2 As SAFEARRAY(Double)*, torque2 As SAFEARRAY(Double)*, bName2 As String*, result As Int*, frame As Int)` | `void` | method GetLoadData |
| `GetBearingSurfaces(surfaces1 As SAFEARRAY(String)*, surfaces2 As SAFEARRAY(String)*)` | `void` | method GetBearingSurfaces |
| `GetBearingSurfacePtrs(surfaces1 As Variant*, surfaces2 As Variant*)` | `void` | method GetBearingSurfacePtrs |
