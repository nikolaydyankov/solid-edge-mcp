<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FlatPatterns

## FlatPatterns

*dispinterface* · `{5BE19213-2A26-449B-A4B4-5254DE3D6012}`

Flatpattern feature collection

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
| `Item(index As Variant)` | [FlatPattern*](FlatPattern.md) | Returns item of the flat pattern collection |
| `Add(ReferenceEdge As Object, [ReferenceFace As Object], [ReferenceVertex As Object], [ModelType As Variant])` | [FlatPattern*](FlatPattern.md) | Adds flat pattern feature |
| `IsValidFace(Face As Object)` | `Boolean` | Determines whether the specified Face is valid input for the Add method. |
