<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / InternalComponents

## InternalComponents

*dispinterface* · `{9C46DF3C-EFA7-4CD7-A32A-FD5634366917}`

Collection of Internal Component objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `ShowBodyFeaturesOnly` | `Boolean` | read/write | Set/Get Show Body features only flag for Modling in Assembly Environment. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [InternalComponent*](InternalComponent.md) | The items in a collection. |
| `DeleteInternalComponent(InternalComponentName As String)` | `void` | Deletes a Internal component and all its references. |
| `CreateInternalComponent(TypeConstant As InternalComponentTypeConstant, InternalComponentName As String, GroundContraint As Boolean, [out] InternalComponent As InternalComponent**, [ParentLocalComponent As Object], [MaterialLibraryName As Variant], [MaterialName As Variant])` | `Object` | Create internal component and its first reference. |
