<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAddInEvents

## ISEAddInEvents

*interface* · `{0F539244-4816-11D2-B5AC-080036E8B802}`

A collection of AddInEvent objects.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OnCommand(CommandID As Long)` | `void` | Occurs when the user selects the button for the associated add-in. |
| `OnCommandHelp(hFrameWnd As Long, HelpCommandID As Long, CommandID As Long)` | `void` | Occurs when the user requests help for the associated add-in. |
| `OnCommandUpdateUI(CommandID As Long, [in,out] CommandFlags As Long*, [out] MenuItemText As String*, [in,out] BitmapID As Long*)` | `void` | Occurs when the user interface needs to be updated. |
