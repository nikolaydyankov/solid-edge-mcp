<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMOrientation

## IDDMOrientation

*dispinterface* · `{AE1C6E6A-43D6-11D5-BFB4-009027DFCC3E}`

IDDMOrientation Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Flipped` | `Long` | read/write | property Flipped |
| `SourceObject` | `Object` | read/write | property SourceObject |
| `I` | `Double` | read-only | property I |
| `J` | `Double` | read-only | property J |
| `K` | `Double` | read-only | property K |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetVector(x As Double, y As Double, z As Double)` | `void` | method SetVector |
| `GetVector(x As Double*, y As Double*, z As Double*)` | `void` | method GetVector |
