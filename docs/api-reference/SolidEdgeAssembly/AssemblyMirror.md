<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyMirror

## AssemblyMirror

*dispinterface* · `{725C9151-AF65-40D4-9057-AEFDF08F0412}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `MirrorPlane` | `Object` | read-only |  |
| `Status` | [AssemblyCopyStatusConstants](enums.md#assemblycopystatusconstants) | read-only |  |
| `Name` | `String` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetDefinition([in,out] inputOccs As SAFEARRAY(Object)*, [in,out] outputOccs As SAFEARRAY(Object)*, [[in,out] actionEnums As Variant*], [[in,out] planeEnums As Variant*], [[in,out] userEnums As Variant*])` | `void` |  |
| `Delete()` | `void` |  |
