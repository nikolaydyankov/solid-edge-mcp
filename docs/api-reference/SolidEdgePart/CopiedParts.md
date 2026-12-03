<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CopiedParts

## CopiedParts

*dispinterface* · `{0555C350-A996-4B17-AC61-DA58B328A53B}`

Returns the copied part collection.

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
| `Item(index As Variant)` | [CopiedPart*](CopiedPart.md) | The items in a collection. |
