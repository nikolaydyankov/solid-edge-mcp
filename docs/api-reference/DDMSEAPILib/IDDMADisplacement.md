<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMADisplacement

## IDDMADisplacement

*dispinterface* · `{FA113E53-1F4F-42AB-AECC-FB0B99074B17}`

IDDMADisplacement Interface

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
| `LocationI` | `Object` | read-only | property LocationI |
| `LocationJ` | `Object` | read-only | property LocationJ |
| `LocationC` | `Object` | read-only | property LocationC |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetLoadData(position1 As SAFEARRAY(Double)*, load1 As SAFEARRAY(Double)*, torque1 As SAFEARRAY(Double)*, bName1 As String*, position2 As SAFEARRAY(Double)*, load2 As SAFEARRAY(Double)*, torque2 As SAFEARRAY(Double)*, bName2 As String*, result As Int*, frame As Int)` | `void` | method GetLoadData |
| `GetBearingSurfaces(surfaces1 As SAFEARRAY(String)*, surfaces2 As SAFEARRAY(String)*)` | `void` | method GetBearingSurfaces |
