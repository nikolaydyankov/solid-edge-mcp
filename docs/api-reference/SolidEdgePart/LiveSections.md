<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / LiveSections

## LiveSections

*dispinterface* · `{B1C01741-FE26-445E-8931-40CD99FAAAB6}`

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
| `Item(index As Variant)` | [LiveSection*](LiveSection.md) | The items in a collection. |
| `Add(RefPlane As Object)` | [LiveSection*](LiveSection.md) |  |
