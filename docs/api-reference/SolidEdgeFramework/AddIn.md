<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / AddIn

## AddIn

*dispinterface* · `{A50D497D-288A-11D2-B586-080036E8B802}`

A control that represents a command added to Solid Edge through the AddIn interface.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `AddInEvents` | [AddInEvents*](AddInEvents.md) | read-only | Returns the AddInEvents object. |
| `Connect` | `Boolean` | read/write | Returns or sets the connected state of an add-in. |
| `Description` | `String` | read/write | Returns a user-specified description of the referenced object. |
| `GUID` | `String` | read-only | Returns the GUID for the referenced AddIn object. |
| `GuiVersion` | `Long` | read/write | Sets and returns the version of the GUI for the referenced AddIn object. |
| `Object` | `Object` | read/write | Returns the dispatch interface associated with the site. |
| `ProgID` | `String` | read-only | Returns the ProgID obtained from the registry entry for the referenced AddIn object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetAddInInfo(InstanceHandle As Long, EnvironmentCatID As String, CategoryName As String, IDColorBitmapMedium As Long, IDColorBitmapLarge As Long, IDMonochromeBitmapMedium As Long, IDMonochromeBitmapLarge As Long, NumberOfCommands As Long, CommandNames As SAFEARRAY(String)*, [in,out] CommandIDs As SAFEARRAY(Long)*)` | `void` | Sets the parameters for the referenced AddIn object. |
| `AddCommand(EnvironmentCatID As String, CommandName As String, CommandID As Long)` | `Long` | Adds a command not included in any of the calls to SetAddInInfo. |
| `AddCommandBarButton(EnvironmentCatID As String, CommandBarName As String, CommandID As Long)` | [CommandBarButton*](CommandBarButton.md) | Adds buttons to a command bar. |
