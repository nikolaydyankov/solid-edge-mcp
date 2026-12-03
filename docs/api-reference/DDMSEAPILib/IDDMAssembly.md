<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMAssembly

## IDDMAssembly

*dispinterface* · `{AE1C6E38-43D6-11D5-BFB4-009027DFCC3E}`

IDDMAssembly Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `MechanismIsActive` | `Long` | read-only | property MechanismIsActive |
| `Mechanism` | `Object` | read-only | property Mechanism |
| `Assembly` | `Object` | read-only | property Assembly |
| `BlockUpdates` | `Long` | read/write | property BlockUpdates |
| `MechanismNames` | `SAFEARRAY(String)` | read-only | property MechanismNames |
| `ActiveMechanism` | `String` | read-only | property ActiveMechanism |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `CreateMechanism(MechanismName As String, [maptype As DDMAutoMapParts = 3])` | `void` | method CreateMechanism |
| `DeleteMechanism(MechanismName As String)` | `void` | method DeleteMechanism |
| `ActivateMechanism(MechanismName As String)` | `void` | method ActivateMechanism |
| `CopyMechanism(SourceMechanismName As String, NewMechanismName As String)` | `void` | method CopyMechanism |
| `RenameMechanism(OldMechanismName As String, NewMechanismName As String)` | `void` | method RenameMechanism |
