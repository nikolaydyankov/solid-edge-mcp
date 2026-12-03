<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Holes2d

## Holes2d

*dispinterface* · `{23170A55-F049-11CE-8013-080036CE6C02}`

A collection of Hole2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Hole2d*](Hole2d.md) | The items in a collection. |
| `Add(XCenter As Double, YCenter As Double)` | [Hole2d*](Hole2d.md) | Adds an occurrence of the referenced object. |
