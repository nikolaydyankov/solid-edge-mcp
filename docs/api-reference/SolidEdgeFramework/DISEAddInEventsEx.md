<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DISEAddInEventsEx

## DISEAddInEventsEx

*dispinterface* · `{2F2F586E-00F1-4992-BBCB-C9987D30797A}`

A collection of AddInEvent objects.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OnCommand(nCmdID As Long)` | `void` | Occurs when the user selects the button for the associated add-in. |
| `OnCommandHelp(hFrameWnd As Long, uHelpCommand As Long, nCmdID As Long)` | `void` | Occurs when the user requests help for the associated add-in. |
| `OnCommandUpdateUI(nCmdID As Long, [in,out] lCmdFlags As Long*, [out] MenuItemText As String*, [in,out] nIDBitmap As Long*)` | `void` | Occurs when the user interface needs to be updated. |
| `OnCommandOnLineHelp(uHelpCommand As Long, nCmdID As Long, [out] HelpURL As String*)` | `void` | Occurs when the user requests help for the associated add-in. |
