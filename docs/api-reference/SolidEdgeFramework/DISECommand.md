<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DISECommand

## DISECommand

*dispinterface* · `{CA3F01D2-CDCA-11D1-91C2-08003601BE21}`

Provides interfaces for Visual Basic users to capture user input to process Solid Edge events.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Mouse` | [Mouse*](Mouse.md) | read-only | Returns the MouseEvents object. |
| `Window` | [CommandWindow*](CommandWindow.md) | read-only | Returns the Window object. |
| `Done` | `Boolean` | read/write | Sets and returns the command finished property. |
| `OnEditOwnerChange` | `Long` | read/write | Sets and returns the termination property for edit owner changes. |
| `OnEnvironmentChange` | `Long` | read/write | Sets and returns the termination property for environment changes. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Start()` | `void` | Runs the referenced Command object. |
