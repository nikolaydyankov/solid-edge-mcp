<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAddInEventsEx2

## ISEAddInEventsEx2

*interface* · `{EADFA570-C1F0-45E8-A5FE-D7FF9274FC46}`

A collection of AddInEvent objects.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OnCommand(CommandID As Long, Context As ShortCutMenuContextConstants, ActiveDocumentType As DocumentTypeConstants, pActiveDocument As Object, pActiveWindow As Object, pActiveSelectSet As Object)` | `void` | Occurs when the user selects the button for the associated add-in. |
| `OnCommandHelp(hFrameWnd As Long, HelpCommandID As Long, CommandID As Long)` | `void` | Occurs when the user requests help for the associated add-in. |
| `OnCommandUpdateUI(CommandID As Long, Context As ShortCutMenuContextConstants, ActiveDocumentType As DocumentTypeConstants, pActiveDocument As Object, pActiveWindow As Object, pActiveSelectSet As Object, [in,out] CommandFlags As Long*, [out] MenuItemText As String*, [in,out] BitmapID As Long*)` | `void` | Occurs when the user interface needs to be updated. |
| `OnCommandOnLineHelp(HelpCommandID As Long, CommandID As Long, [out] HelpURL As String*)` | `void` | Occurs when the user requests help for the associated add-in. |
