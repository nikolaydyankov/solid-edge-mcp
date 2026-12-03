<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Ribs

## Ribs

*dispinterface* · `{D972B914-A413-11CE-818E-0800363A1E02}`

A collection of Rib objects.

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
| `Item(index As Variant)` | [Rib*](Rib.md) | The items in a collection. |
| `Add(RibProfile As Profile*, ProfileExtensionType As FeaturePropertyConstants, ThicknessType As FeaturePropertyConstants, MaterialSide As FeaturePropertyConstants, ThicknessSide As FeaturePropertyConstants, Thickness As Double, [FiniteDepth As Variant])` | [Rib*](Rib.md) | Adds an occurrence of the referenced object. |
