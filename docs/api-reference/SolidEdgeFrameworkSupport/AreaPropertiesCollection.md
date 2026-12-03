<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / AreaPropertiesCollection

## AreaPropertiesCollection

*dispinterface* · `{3028FB09-DC90-43E3-A533-EA6B07C0B557}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Count` | `Long` | read-only |  |
| `Parent` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AreaProperties*](AreaProperties.md) |  |
| `Add(ParentBoundariesCount As Long, ParentBoundaries As SAFEARRAY(Object)*, xFloodPoint As Double, yFloodPoint As Double)` | [AreaProperties*](AreaProperties.md) |  |
