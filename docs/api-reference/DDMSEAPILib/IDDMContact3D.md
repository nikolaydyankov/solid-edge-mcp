<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMContact3D

## IDDMContact3D

*dispinterface* · `{7C9BC432-DC7C-4118-B3B8-021DBA047F5F}`

IDDMContact3D Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `name` | `String` | read/write | property Name |
| `type` | [DDMElementType](enums.md#ddmelementtype) | read-only | property Type |
| `id` | `Long` | read-only | property ID |
| `Suppressed` | `Long` | read/write | property Suppressed |
| `Valid` | `Long` | read-only | property Valid |
| `PartSources(set As Long)` | `Object` | read-only | property PartSources |
| `TwoPartSets` | `Long` | read-only | property TwoPartSets |
| `ContactProperties` | `Object` | read-only | property ContactProperties |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddPartSource(set As Long, pPart As Object)` | `void` | method AddPartSource |
| `RemovePartSource(pPart As Object)` | `void` | method RemovePartSource |
| `RemovePartSet(set As Long)` | `void` | method RemovePartSet |
