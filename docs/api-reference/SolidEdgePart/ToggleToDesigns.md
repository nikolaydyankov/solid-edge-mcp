<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ToggleToDesigns

## ToggleToDesigns

*dispinterface* · `{3318C4A5-34A7-46E2-A3EB-97C9356CFC71}`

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
| `Item(index As Variant)` | [ToggleToDesign*](ToggleToDesign.md) |  |
| `Add(NumOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | [ToggleToDesign*](ToggleToDesign.md) |  |
