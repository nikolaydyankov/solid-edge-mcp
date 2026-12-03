<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Zones

## Zones

*dispinterface* · `{80E737D2-E5F4-4E54-BBDE-EE0C3773FEBB}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Count` | `Long` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Zone*](Zone.md) |  |
| `Add(Point1x As Double, Point1y As Double, Point1z As Double, Point2x As Double, Point2y As Double, Point2z As Double)` | [Zone*](Zone.md) |  |
| `Delete(Name As String)` | `void` |  |
| `Save()` | `void` |  |
| `Cut(Name As String)` | `void` |  |
| `Paste()` | [Zone*](Zone.md) |  |
| `Show()` | `void` |  |
| `Hide()` | `void` |  |
| `IsVisible()` | `Boolean` |  |
