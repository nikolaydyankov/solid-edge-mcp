<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BreakCorners

## BreakCorners

*dispinterface* · `{10915F10-90BF-11D0-A1AB-0800360B1403}`

A collection of BreakCorner objects.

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
| `Item(index As Variant)` | [BreakCorner*](BreakCorner.md) | The items in a collection. |
| `Add(nChamferType As FeaturePropertyConstants, NumberOfEdgeSets As Long, EdgeSetArray As Variant, SetbackDistance As Double)` | [BreakCorner*](BreakCorner.md) | Adds an occurrence of the referenced object. |
