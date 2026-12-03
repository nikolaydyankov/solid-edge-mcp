<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Harnesses

## Harnesses

*dispinterface* · `{EED72BE4-1604-450C-AFB0-058797320E0B}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Harness*](Harness.md) |  |
| `Add()` | [Harness*](Harness.md) |  |
| `CreateFromNetlistImporter(CompanyName As String, ComponentFilePath As String, ConnectionFilePath As String, [vbSaveHarnessImportOnFailure As Variant])` | `void` |  |
