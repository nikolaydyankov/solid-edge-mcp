<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMLinearAcceleration

## IDDMLinearAcceleration

*dispinterface* · `{86A6307E-DE49-4CBA-967C-8C7E0B5F831D}`

IDDMLinearAcceleration Interface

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
| `GlobalScale` | `Long` | read/write | property GlobalScale |
| `LocalScaleValue` | `Double` | read/write | property LocalScaleValue |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetLoadData(position1 As SAFEARRAY(Double)*, load1 As SAFEARRAY(Double)*, torque1 As SAFEARRAY(Double)*, bName1 As String*, position2 As SAFEARRAY(Double)*, load2 As SAFEARRAY(Double)*, torque2 As SAFEARRAY(Double)*, bName2 As String*, result As Int*, frame As Int)` | `void` | method GetLoadData |
| `GetBearingSurfaces(surfaces1 As SAFEARRAY(String)*, surfaces2 As SAFEARRAY(String)*)` | `void` | method GetBearingSurfaces |
