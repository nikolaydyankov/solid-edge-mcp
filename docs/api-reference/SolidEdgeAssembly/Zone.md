<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Zone

## Zone

*dispinterface* · `{8FA6BF9C-4B30-45FB-B229-6EC5DC56D627}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Name` | `String` | read/write |  |
| `Overlap` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetPoints([out] Point1x As Double*, [out] Point1y As Double*, [out] Point1z As Double*, [out] Point2x As Double*, [out] Point2y As Double*, [out] Point2z As Double*)` | `void` |  |
| `SetPoints(Point1x As Double, Point1y As Double, Point1z As Double, Point2x As Double, Point2y As Double, Point2z As Double)` | `void` |  |
| `CopyToClipboard()` | `void` |  |
| `PopulateFromClipboard()` | `void` |  |
| `Show()` | `void` |  |
| `Hide()` | `void` |  |
| `IsVisible()` | `Boolean` |  |
| `ShowParts()` | `void` |  |
| `HideParts()` | `void` |  |
| `ShowOnlyParts()` | `void` |  |
| `AddPartsToSelectSet()` | `void` |  |
