<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAddInEx2

## ISEAddInEx2

*interface* · inherits [ISEAddInEx](ISEAddInEx.md) · `{8517E9E0-387B-45D1-8DCD-AC9388224E35}`

A control that represents a command added to Solid Edge through the AddIn interface.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetAddInInfoEx2(ResourceFilename As String, EnvironmentCatID As String, CategoryName As String, IDColorBitmapMedium As Long, IDColorBitmapLarge As Long, IDMonochromeBitmapMedium As Long, IDMonochromeBitmapLarge As Long, NumberOfCommands As Long, CommandNames As SAFEARRAY(String)*, [in,out] CommandIDs As SAFEARRAY(Long)*, CommandButtonStyles As SAFEARRAY(Long)*)` | `void` | Sets the parameters for the referenced AddIn object. |
