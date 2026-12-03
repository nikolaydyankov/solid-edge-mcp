<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SketchBlocks

## SketchBlocks

*dispinterface* · `{CD8078AD-BB16-41AD-8BD9-7BDDFBB37D8D}`

Blocks collection.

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
| `Item(index As Variant)` | [SketchBlock*](SketchBlock.md) | The items in a collection. |
| `Add(Name As String, xOrigin As Double, yOrigin As Double, [ScaleDimsAndAnnot As Variant], [DeleteSelectedGraphics As Variant])` | [SketchBlock*](SketchBlock.md) | Adds an occurrence of the referenced object. |
| `CopyBlock(BlockToCopy As SketchBlock*)` | [SketchBlock*](SketchBlock.md) | Copy a block to this collection using the specified name. |
| `AddBlockByFile(FileName As String)` | [SketchBlock*](SketchBlock.md) | Creates a block from the specified file. |
| `ReplaceBlock(BlockToCopy As SketchBlock*)` | [SketchBlock*](SketchBlock.md) | Replaces the block in this collection with the specified block from another file. |
