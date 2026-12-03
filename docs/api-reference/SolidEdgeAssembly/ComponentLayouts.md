<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / ComponentLayouts

## ComponentLayouts

*dispinterface* · `{FF5A2959-C266-4B9D-B91C-5E5B36CFA72B}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Count` | `Long` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [ComponentLayout*](ComponentLayout.md) |  |
| `Add(AsmRefPlane As AsmRefPlane*, [ReturnExisting As Variant], [[out] Status As Variant*])` | [ComponentLayout*](ComponentLayout.md) |  |
