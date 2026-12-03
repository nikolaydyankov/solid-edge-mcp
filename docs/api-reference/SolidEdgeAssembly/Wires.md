<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Wires

## Wires

*dispinterface* · `{09C8D54B-6720-4E2E-840C-D4628CC848C1}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Type` | [HarnessTypeConstants](enums.md#harnesstypeconstants) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Wire*](Wire.md) |  |
| `Add(NumberOfPaths As Long, PathArray As SAFEARRAY(Object)*, PathDirectionArray As SAFEARRAY(Boolean)*, ConductorDescription As String)` | [Wire*](Wire.md) |  |
