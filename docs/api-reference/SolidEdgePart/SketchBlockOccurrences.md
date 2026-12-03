<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SketchBlockOccurrences

## SketchBlockOccurrences

*dispinterface* · `{CD8078B1-BB16-41AD-8BD9-7BDDFBB37D8D}`

Returns the BlockOccurrences collection.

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
| `Item(index As Variant)` | [SketchBlockOccurrence*](SketchBlockOccurrence.md) | The items in a collection. |
| `Add(BlockName As String, xOrigin As Double, yOrigin As Double, [BlockViewName As Variant], [Scale As Variant], [Rotation As Variant])` | [SketchBlockOccurrence*](SketchBlockOccurrence.md) | Adds an occurrence of the referenced object. |
