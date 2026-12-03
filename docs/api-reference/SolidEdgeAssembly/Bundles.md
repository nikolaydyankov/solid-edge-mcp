<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Bundles

## Bundles

*dispinterface* · `{9E4E11CE-71EB-482B-B8E7-F1DFAF52CA85}`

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
| `Item(Index As Variant)` | [Bundle*](Bundle.md) |  |
| `Add(NumberOfPaths As Long, PathArray As SAFEARRAY(Object)*, PathDirectionArray As SAFEARRAY(Boolean)*, NumberOfConductors As Long, ConductorArray As SAFEARRAY(Object)*, SplitPathArray As SAFEARRAY(Object)*, SplitPathDirectionArray As SAFEARRAY(Boolean)*, ConductorDescription As String)` | [Bundle*](Bundle.md) |  |
