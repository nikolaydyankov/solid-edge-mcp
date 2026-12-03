<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyGroup

## AssemblyGroup

*dispinterface* · `{A3C25D76-C2E5-4A35-8810-4F35AB5D5F58}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | write-only |  |
| `NumComponents` | `Long` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
| `UnGroup()` | `void` |  |
| `AddToGroup(NumComponents As Long, [in,out] Components As SAFEARRAY(Object)*)` | `void` |  |
| `RemoveFromGroup(NumComponents As Long, [in,out] Components As SAFEARRAY(Object)*)` | `void` |  |
| `GetComponents([in,out] Components As SAFEARRAY(Object)*)` | `void` |  |
| `Packed()` | `Boolean` |  |
| `Unpack()` | `void` |  |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
