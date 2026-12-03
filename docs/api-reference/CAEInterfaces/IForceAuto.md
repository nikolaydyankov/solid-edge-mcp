<!-- CAEInterfaces (CAEInterfaces.tlb) -->
[CAEInterfaces](README.md) / IForceAuto

## IForceAuto

*dispinterface* · `{ABABABC1-0094-4A7F-B208-727C2FC81094}`

IForceAuto Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ParasolidID` | `Long` | read/write | property ParasolidID |
| `GeometryType` | `Long` | read/write | property GeometryType |
| `Magnitude` | `Double` | read/write | property Magnitude |
| `Flip` | `Long` | read/write | property bFlip |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetDirection([out] dx As Double*, [out] dy As Double*, [out] dz As Double*)` | `void` | method GetDirection |
| `SetDirection(dx As Double, dy As Double, dz As Double)` | `void` | method SetDirection |
