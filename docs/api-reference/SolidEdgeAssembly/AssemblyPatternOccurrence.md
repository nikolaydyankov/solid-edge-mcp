<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyPatternOccurrence

## AssemblyPatternOccurrence

*dispinterface* · `{AE397250-071D-42E9-94AB-7725140A5D98}`

An assembly pattern occurrence.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Suppress` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOccurrences([in,out] Occurrences As SAFEARRAY(Object)*)` | `void` | Returns the specified occurrences. |
| `GetPosition([out] Row As Long*, [out] Col As Long*)` | `void` | Returns the position. |
