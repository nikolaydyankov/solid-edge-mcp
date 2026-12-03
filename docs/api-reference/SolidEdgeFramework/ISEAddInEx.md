<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAddInEx

## ISEAddInEx

*interface* · inherits [ISEAddIn](ISEAddIn.md) · `{DC601E2F-5BB3-4BF2-A9C7-03E60975E897}`

A control that represents a command added to Solid Edge through the AddIn interface.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `AddInEdgeBarEvents` | [AddInEdgeBarEvents](AddInEdgeBarEvents.md) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetAddInInfoEx(ResourceFilename As String, EnvironmentCatID As String, CategoryName As String, IDColorBitmapMedium As Long, IDColorBitmapLarge As Long, IDMonochromeBitmapMedium As Long, IDMonochromeBitmapLarge As Long, NumberOfCommands As Long, CommandNames As SAFEARRAY(String)*, [in,out] CommandIDs As SAFEARRAY(Long)*)` | `void` | Sets the parameters for the referenced AddIn object. |
