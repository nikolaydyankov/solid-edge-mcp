<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Thinwalls

## Thinwalls

*dispinterface* · `{D972B916-A413-11CE-818E-0800363A1E02}`

A collection of Thinwall objects.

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
| `Item(index As Variant)` | [ThinWall*](ThinWall.md) | The items in a collection. |
| `Add(ThicknessSide As FeaturePropertyConstants, CommonThickness As Double, [OpenFaces As Variant], [NumberOfUniqueThicknesses As Variant], [UniqueThicknessesArray As Variant], [UniqueThicknessFaceListArray As Variant])` | [ThinWall*](ThinWall.md) | Adds an occurrence of the referenced object. |
