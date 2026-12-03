<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Terminals

## Terminals

*dispinterface* · `{91FA1401-9F24-4A37-921E-99F1AA74F568}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Terminal*](Terminal.md) |  |
| `AddTerminal(TerminalID As String)` | `Object` |  |
