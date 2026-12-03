<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SketchBlockViews

## SketchBlockViews

*dispinterface* · `{CD8078AF-BB16-41AD-8BD9-7BDDFBB37D8D}`

Blocks collection.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Block` | [SketchBlock*](SketchBlock.md) | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [SketchBlockView*](SketchBlockView.md) | The items in a collection. |
| `Add(Name As String, xOrigin As Double, yOrigin As Double, [DeleteSelectedGraphics As Variant])` | [SketchBlockView*](SketchBlockView.md) | Adds an occurrence of the referenced object. |
