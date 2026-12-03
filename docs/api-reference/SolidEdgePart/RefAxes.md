<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RefAxes

## RefAxes

*dispinterface* · `{102510B0-62EF-11CE-9556-0800361FFA01}`

A collection of RefAxis objects.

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
| `Item(index As Variant)` | [RefAxis*](RefAxis.md) | The items in a collection. |
