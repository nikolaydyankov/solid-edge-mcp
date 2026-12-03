<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / AnnotAlignmentShapes

## AnnotAlignmentShapes

*dispinterface* · `{F07F9BA5-DCDB-463D-92D3-259778E7734E}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AnnotAlignmentShape*](AnnotAlignmentShape.md) | The items in a collection. |
| `AddAnnotAlignmentShape(ppPointsX As SAFEARRAY(Double)*, ppPointsY As SAFEARRAY(Double)*)` | [AnnotAlignmentShape*](AnnotAlignmentShape.md) |  |
