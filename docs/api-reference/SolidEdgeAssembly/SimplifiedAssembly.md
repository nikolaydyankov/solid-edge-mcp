<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / SimplifiedAssembly

## SimplifiedAssembly

*dispinterface* · `{A4CFE769-D9F5-41F1-883E-50444EF4E60F}`

Simplified Assembly

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Gets the application object |
| `Parent` | `Object` | read-only | Gets the parent object |
| `ActivateSimplifiedAssembly` | `Boolean` | read/write | Activates the simplified Assembly |
| `SimplificationType` | [SimplifiedAssemblyMode](enums.md#simplifiedassemblymode) | read-only | Gets the type of simplification i.e Visible or Modeled |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Gets the type of object |
| `SimplifiedModel` | `Object` | read-only | Gets the interface to the Simplified Assembly model Part document |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `UpdateSimplifiedAssembly()` | `void` | Updates the simplified Assembly with new values |
| `DeleteSimplifiedAssembly()` | `void` | Updates the simplified Assembly with new values |
| `EditVisibleFaces(NumOccurrenceExclude As Long, OccurrenceExclude As SAFEARRAY(Object)*, dExcludeRangeRatio As Double, NumOccurrenceInclude As Long, OccurrenceInclude As SAFEARRAY(Object)*, CopyType As VisibilityBasedSimplifiedAssemblyCopyType)` | `void` | Edits the parameters for Visible faces |
| `GetVisibleFaceInputs([out] NumOccurrenceExclude As Long*, [in,out] OccurrenceExclude As SAFEARRAY(Object)*, [out] dExcludeRangeRatio As Double*, [out] NumOccurrenceInclude As Long*, [in,out] OccurrenceInclude As SAFEARRAY(Object)*, [in,out] CopyType As VisibilityBasedSimplifiedAssemblyCopyType*)` | `void` | Gets the parameters for the Visible faces |
| `SaveSimplifiedAssemblyAs(SaveFileName As String)` | `void` | Saves the simplified assembly |
