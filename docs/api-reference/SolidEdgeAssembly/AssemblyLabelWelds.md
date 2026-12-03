<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyLabelWelds

## AssemblyLabelWelds

*dispinterface* · `{D1FCAACF-A7EB-4AAE-A1A9-A62B3E15061E}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Count` | `Long` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AssemblyLabelWeld*](AssemblyLabelWeld.md) |  |
| `Add(NumberOfEdges As Long, Edges As SAFEARRAY(Object)*, pLabelWeldDataObject As Object)` | [AssemblyLabelWeld*](AssemblyLabelWeld.md) |  |
