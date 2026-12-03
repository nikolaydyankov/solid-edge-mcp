<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ResizeRounds

## ResizeRounds

*dispinterface* · `{C459902C-016E-4E8D-8233-785C61A313A4}`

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
| `Item(index As Variant)` | [ResizeRound*](ResizeRound.md) |  |
| `Add(NumOfRoundFaces As Long, FaceArray As SAFEARRAY(Object)*, dRadius As Double)` | [ResizeRound*](ResizeRound.md) |  |
