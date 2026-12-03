<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DISEAddInEventsEx2

## DISEAddInEventsEx2

*dispinterface* · `{76E0E7D9-E28B-43E6-91E6-2854C5FDE18B}`

A collection of AddInEvent objects.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OnCommand(nCmdID As Long, Context As Long, ActiveDocumentType As Long, pActiveDocument As Object, pActiveWindow As Object, pActiveSelectSet As Object)` | `void` | Occurs when the user selects the button for the associated add-in. |
| `OnCommandHelp(hFrameWnd As Long, uHelpCommand As Long, nCmdID As Long)` | `void` | Occurs when the user requests help for the associated add-in. |
| `OnCommandUpdateUI(nCmdID As Long, Context As Long, ActiveDocumentType As Long, pActiveDocument As Object, pActiveWindow As Object, pActiveSelectSet As Object, [in,out] lCmdFlags As Long*, [out] MenuItemText As String*, [in,out] nIDBitmap As Long*)` | `void` | Occurs when the user interface needs to be updated. |
| `OnCommandOnLineHelp(uHelpCommand As Long, nCmdID As Long, [out] HelpURL As String*)` | `void` | Occurs when the user requests help for the associated add-in. |
