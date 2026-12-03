<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Duplicates

## Duplicates

*dispinterface* · hidden · `{F8252FD0-EB00-49BC-AEA8-B68AD4651204}`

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
| `Item(index As Variant)` | [Duplicate*](Duplicate.md) |  |
| `Add(NumberOfBodies As Variant, Bodies As Variant, SourceOccurrence As Variant, NumberOfTargetOccurrences As Variant, TargetOccurrences As Variant)` | `void` |  |
