<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / DividedParts

## DividedParts

*dispinterface* · `{EAFED80E-A76E-11D3-A3F3-0004AC969A5D}`

Represents a collection of a DividedPart objects.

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
| `Item(index As Variant)` | [DividedPart*](DividedPart.md) | The items in a collection. |
| `Add(CuttingSurface As Object, CutDirection As DividedPartCutDirectionConstants, DocumentName As String)` | [DividedPart*](DividedPart.md) | Adds an occurrence of the referenced object. |
| `Insert(CuttingSurface As Object, CutDirection As DividedPartCutDirectionConstants, DocumentName As String, InsertBefore As DividedPart*)` | [DividedPart*](DividedPart.md) | Adds a DividedPart object to the collection |
