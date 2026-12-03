<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DISEApplicationEvents

## DISEApplicationEvents

*dispinterface* · `{5E23ED5B-64E5-11D1-BA6B-080036230602}`

Fires application events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AfterActiveDocumentChange(theDocument As Object)` | `void` | Occurs after the active document changes. |
| `AfterCommandRun(theCommandID As Long)` | `void` | Occurs after a specified command is run. |
| `AfterDocumentOpen(theDocument As Object)` | `void` | Occurs after a specified document is opened. |
| `AfterDocumentPrint(theDocument As Object, hDC As Long, ModelToDC As SAFEARRAY(Double)*, Rect As SAFEARRAY(Long)*)` | `void` | Occurs after a specified document is printed. |
| `AfterDocumentSave(theDocument As Object)` | `void` | Occurs when a specified document is saved. |
| `AfterEnvironmentActivate(theEnvironment As Object)` | `void` | Occurs when a specified environment is activated. |
| `AfterNewDocumentOpen(theDocument As Object)` | `void` | Occurs after a new document is opened. |
| `AfterNewWindow(theWindow As Object)` | `void` | Occurs after a new document is opened. |
| `AfterWindowActivate(theWindow As Object)` | `void` | Occurs after a specified window is activated. |
| `BeforeCommandRun(theCommandID As Long)` | `void` | Occurs before a specified command is run. |
| `BeforeDocumentClose(theDocument As Object)` | `void` | Occurs before a specified document is closed. |
| `BeforeDocumentPrint(theDocument As Object, hDC As Long, ModelToDC As SAFEARRAY(Double)*, Rect As SAFEARRAY(Long)*)` | `void` | Occurs before a specified document is printed. |
| `BeforeEnvironmentDeactivate(theEnvironment As Object)` | `void` | Occurs before a specified environment is deactivated. |
| `BeforeWindowDeactivate(theWindow As Object)` | `void` | Occurs before a specified window is deactivated. |
| `BeforeQuit()` | `void` | Occurs before the associated application is closed. |
| `BeforeDocumentSave(theDocument As Object)` | `void` | Occurs before a specified document is saved. |
