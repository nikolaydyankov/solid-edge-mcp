<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ResizeBends

## ResizeBends

*dispinterface* · `{1752E1EB-0D65-4485-92A3-A0FA9B90334D}`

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
| `Item(index As Variant)` | [ResizeBend*](ResizeBend.md) |  |
| `Add(NumOfBendFaces As Long, FaceArray As SAFEARRAY(Object)*, dRadius As Double)` | [ResizeBend*](ResizeBend.md) |  |
