<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / SuppressComponent

## SuppressComponent

*dispinterface* · `{2052B07C-7514-46AC-BA34-39D0D12A4CC7}`

Suppresses the components in assembly

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Gets the application object |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `OccurrenceID` | `Long` | read-only | Returns an identifier for the occurrence. |
| `OccurrenceFileName` | `String` | read-only | Returns the name of the data file for the Document object of the active occurrence. |
| `OccurrenceDocument` | `IUnknown` | read-only | Returns the PartDocument object for the active occurrence |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `UnSuppress()` | `void` | Unsuppress the Suppressed component. |
| `Delete()` | `void` | Deletes a Suppressed component. |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
