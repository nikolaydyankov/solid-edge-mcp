<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DISEAddInEvents

## DISEAddInEvents

*dispinterface* · `{0F539245-4816-11D2-B5AC-080036E8B802}`

A collection of AddInEvent objects.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OnCommand(nCmdID As Long)` | `void` | Occurs when the user selects the button for the associated add-in. |
| `OnCommandHelp(hFrameWnd As Long, uHelpCommand As Long, nCmdID As Long)` | `void` | Occurs when the user requests help for the associated add-in. |
| `OnCommandUpdateUI(nCmdID As Long, [in,out] lCmdFlags As Long*, [out] MenuItemText As String*, [in,out] nIDBitmap As Long*)` | `void` | Occurs when the user interface needs to be updated. |
