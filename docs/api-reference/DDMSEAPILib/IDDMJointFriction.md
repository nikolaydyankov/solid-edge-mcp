<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMJointFriction

## IDDMJointFriction

*dispinterface* · `{AE1C6E4C-43D6-11D5-BFB4-009027DFCC3E}`

IDDMJointFriction Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Supported` | `Long` | read-only | property Supported |
| `Enabled` | `Long` | read/write | property Enabled |
| `Coefficient` | `Double` | read/write | property Coefficient |
| `MaterialID1` | `Long` | read/write | property MaterialID1 |
| `MaterialID2` | `Long` | read/write | property MaterialID2 |
| `source` | `Long` | read/write | property Source |
| `DynamicFrictionCoefficient` | `Double` | read/write | property DynamicFrictionCoefficient |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetDimensions(d0 As Double, d1 As Double, d2 As Double)` | `void` | method SetDimensions |
| `GetDimensions(d0 As Double*, d1 As Double*, d2 As Double*)` | `void` | method GetDimensions |
