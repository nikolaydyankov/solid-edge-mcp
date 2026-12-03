<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldChamfers

## WeldChamfers

*dispinterface* · `{2C3367F3-64BD-11D4-BB3B-00C04F79BEA5}`

Represents a collection of WeldChamfer objects.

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
| `Item(index As Variant)` | [WeldChamfer*](WeldChamfer.md) | The items in a collection. |
| `AddEqualSetback(NumberOfEdgeSets As Long, EdgeSetArray As Variant, SetbackDistance As Double)` | [WeldChamfer*](WeldChamfer.md) | Creates one or more Chamfer objects from an array of edge sets. |
| `AddUnequalSetback(NumberOfReferenceFaces As Long, ReferenceFaceSetArray As Variant, NumberOfEdgeSets As Long, EdgeSetArray As Variant, SetbackDistance1 As Double, SetbackDistance2 As Double)` | [WeldChamfer*](WeldChamfer.md) | Creates one or more Chamfer objects of unequal setback distances. |
| `AddSetbackAngle(NumberOfReferenceFaces As Long, ReferenceFaceSetArray As Variant, NumberOfEdgeSets As Long, EdgeSetArray As Variant, SetbackDistance As Double, Angle As Double)` | [WeldChamfer*](WeldChamfer.md) | Creates one or more Chamfer objects at a specified angle. |
