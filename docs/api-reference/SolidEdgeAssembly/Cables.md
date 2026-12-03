<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Cables

## Cables

*dispinterface* · `{1EBFCF91-8560-4AE2-80E0-BF0E02784074}`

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
| `Item(Index As Variant)` | [Cable*](Cable.md) |  |
| `Add(NumberOfPaths As Long, PathArray As SAFEARRAY(Object)*, PathDirectionArray As SAFEARRAY(Boolean)*, NumberOfWires As Long, WireArray As SAFEARRAY(Object)*, SplitPathArray As SAFEARRAY(Object)*, SplitPathDirectionArray As SAFEARRAY(Boolean)*, ConductorDescription As String)` | [Cable*](Cable.md) |  |
