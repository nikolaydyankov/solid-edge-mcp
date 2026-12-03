<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SimplifiedModels

## SimplifiedModels

*dispinterface* · `{87E2D5E0-153F-11D4-A9A5-00C04F79B2B4}`

Represents a collection of Simplified Models on a Document.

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
| `Item(index As Variant)` | [SimplifiedModel*](SimplifiedModel.md) | The items in a collection. |
| `Add(DetailedModel As Object)` | [SimplifiedModel*](SimplifiedModel.md) | Adds an occurrence of the referenced object. |
