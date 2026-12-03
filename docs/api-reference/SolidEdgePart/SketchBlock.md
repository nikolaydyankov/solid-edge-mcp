<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SketchBlock

## SketchBlock

*dispinterface* · `{CD8078AC-BB16-41AD-8BD9-7BDDFBB37D8D}`

Represents a block.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `OccurrenceCount` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `ScaleDimAndAnnot` | `Boolean` | read/write | Whether or not dimensions and annotations should use the block scale. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Views` | [SketchBlockViews*](SketchBlockViews.md) | read-only | Block views collection |
| `DefaultView` | [SketchBlockView*](SketchBlockView.md) | read/write | Gets or sets the default view associated with a block. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
