<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ToggleToConstructions

## ToggleToConstructions

*dispinterface* · `{8ED0033B-616E-4FBA-AF70-0A784C8D1C93}`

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
| `Item(index As Variant)` | [ToggleToConstruction*](ToggleToConstruction.md) |  |
| `Add(NumOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | [ToggleToConstruction*](ToggleToConstruction.md) |  |
