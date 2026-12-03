<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Images2d

## Images2d

*dispinterface* · `{A60552C7-6DF6-4383-A86A-962215700B28}`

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
| `Item(Index As Variant)` | [Image2d*](Image2d.md) | The items in a collection. |
| `AddImage(blink As Boolean, ImageDocumentName As String)` | [Image2d*](Image2d.md) | Adds an image to the collection. |
| `AddDecalImage(Link As Boolean, ImageDocumentName As String)` | [Image2d*](Image2d.md) | Adds a decal image to the collection. |
