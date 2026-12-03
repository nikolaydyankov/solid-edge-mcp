<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / VirtualComponent

## VirtualComponent

*dispinterface* · `{70B1DE86-948A-42FE-ACB9-A551429DDDDA}`

A virtual component object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only |  |
| `Name` | `String` | read/write |  |
| `VirtualComponentType` | [VirtualComponentTypeConstants](enums.md#virtualcomponenttypeconstants) | read-only |  |
| `Properties` | `Object` | read-only |  |
| `VirtualComponentOccurrences` | [VirtualComponentOccurrences*](VirtualComponentOccurrences.md) | read-only |  |
| `PublishPath` | `String` | read/write |  |
| `TemplateName` | `String` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
| `SetGeometry(NumElements As Long, [in,out] GeomElements As SAFEARRAY(Object)*)` | `void` |  |
| `GetGeometry([out] NumElements As Long*, [in,out] GeomElements As SAFEARRAY(Object)*)` | `void` |  |
| `RemoveGeometry(NumElements As Long, [in,out] GeomElements As SAFEARRAY(Object)*)` | `void` |  |
| `UpdateComponent([[out] ComponentStatusConstants As Variant*])` | `void` |  |
