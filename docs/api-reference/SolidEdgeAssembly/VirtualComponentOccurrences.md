<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / VirtualComponentOccurrences

## VirtualComponentOccurrences

*dispinterface* · `{42C7CB2F-7E5F-4262-B1F7-C0FAD057368D}`

A collection of VirtualComponentOccurrence objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [VirtualComponentOccurrence*](VirtualComponentOccurrence.md) |  |
| `Add(VirtualComponentName As String, VirtualComponentType As VirtualComponentTypeConstants, [out] ComponentStatusConstants As VirtualComponentStatusConstants*)` | [VirtualComponentOccurrence*](VirtualComponentOccurrence.md) |  |
| `AddAsPreDefined(FileName As String, [out] ComponentStatusConstants As VirtualComponentStatusConstants*)` | [VirtualComponentOccurrence*](VirtualComponentOccurrence.md) |  |
| `AddBIDM(bstrDocumentNumber As String, bstrRevisionID As String, VirtualComponentType As VirtualComponentTypeConstants, [out] ComponentStatusConstants As VirtualComponentStatusConstants*)` | [VirtualComponentOccurrence*](VirtualComponentOccurrence.md) | Adds Virtual Component Occurrence |
