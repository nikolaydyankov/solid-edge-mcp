<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Rebends

## Rebends

*dispinterface* · `{E1F51008-178A-11D1-BC13-08003641AB02}`

A collection of Rebend objects.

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
| `Item(index As Variant)` | [Rebend*](Rebend.md) | The items in a collection. |
| `Add(pBends As Object)` | [Rebend*](Rebend.md) | Adds an occurrence of the referenced object. |
