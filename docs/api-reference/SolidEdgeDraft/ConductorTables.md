<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ConductorTables

## ConductorTables

*dispinterface* · `{556577D4-6738-4FCA-9099-459AD8C3D0CA}`

Represents a collection of ConductorTable objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [ConductorTable*](ConductorTable.md) | The items in a collection. |
| `Add(pDrawingView As DrawingView*)` | [ConductorTable*](ConductorTable.md) | Adds an occurrence of the referenced object. |
