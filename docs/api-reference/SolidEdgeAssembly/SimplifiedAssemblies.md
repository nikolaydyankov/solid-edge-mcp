<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / SimplifiedAssemblies

## SimplifiedAssemblies

*dispinterface* · `{A9F62364-E17E-49BF-BF1D-FEEA1B8A14D9}`

Simplified Assemblies

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Gets the application object |
| `Parent` | `Object` | read-only | This gets the Parent object |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only | Gets the total number of simplified assemblies in the collection |
| `AddVisible(NumOccurrenceExclude As Long, OccurrenceExclude As SAFEARRAY(Object)*, dExcludeRangeRatio As Double, NumOccurrenceInclude As Long, OccurrenceInclude As SAFEARRAY(Object)*, CopyType As VisibilityBasedSimplifiedAssemblyCopyType)` | [SimplifiedAssembly*](SimplifiedAssembly.md) | read-only | Adds a visible simplified assembly |
| `AddModel` | [SimplifiedAssembly*](SimplifiedAssembly.md) | read-only | Adds modeled simplified Assembly |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [SimplifiedAssembly*](SimplifiedAssembly.md) | Gets the item with the specified number or name |
