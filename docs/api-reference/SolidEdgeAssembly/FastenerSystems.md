<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / FastenerSystems

## FastenerSystems

*dispinterface* · `{B3019A95-39D7-4259-9F64-B5FA06BB26E8}`

Represents Fastener Systems.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOccurrences([out] NumOfMasters As Long*, [in,out] Occurrences As SAFEARRAY(Object)*)` *(hidden)* | `void` |  |
| `GetComponents(master As IUnknown, [out] NoOfcomp As Long*, [in,out] Occurrences As SAFEARRAY(Object)*)` *(hidden)* | `void` |  |
| `Item(Index As Variant)` | [FastenerSystem*](FastenerSystem.md) |  |
| `GetOccurrencesEx([out] NumOfSources As Long*, [in,out] Occurrences As SAFEARRAY(Object)*)` | `void` |  |
| `GetComponentsEx(Source As IUnknown, [out] NoOfcomp As Long*, [in,out] Occurrences As SAFEARRAY(Object)*)` | `void` |  |
