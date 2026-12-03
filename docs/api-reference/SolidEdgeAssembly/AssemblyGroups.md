<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyGroups

## AssemblyGroups

*dispinterface* · `{A4390FCA-89ED-4321-9CE4-66C863EA9163}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AssemblyGroup*](AssemblyGroup.md) | The items in a collection. |
| `Add(NumComponents As Long, [in,out] Components As SAFEARRAY(Object)*)` | [AssemblyGroup*](AssemblyGroup.md) |  |
| `AddPacked(Occurrence As Object)` | [AssemblyGroup*](AssemblyGroup.md) |  |
