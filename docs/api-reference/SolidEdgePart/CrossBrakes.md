<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CrossBrakes

## CrossBrakes

*dispinterface* · `{4554348C-E20C-4E2D-A222-04092215A560}`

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
| `Item(index As Variant)` | [CrossBrake*](CrossBrake.md) |  |
| `AddCrossBrake(NumOfFaces As Long, FaceArray As SAFEARRAY(Object)*, NumOfInputLines As Long, LineArray As SAFEARRAY(Object)*, BendAngle As Double, BendDirection As FeaturePropertyConstants)` | [CrossBrake*](CrossBrake.md) |  |
