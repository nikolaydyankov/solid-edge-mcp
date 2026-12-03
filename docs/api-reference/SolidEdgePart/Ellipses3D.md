<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Ellipses3D

## Ellipses3D

*dispinterface* · `{0918FDF3-182A-49B5-97C1-9041D7C1875B}`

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
| `Item(index As Variant)` | [Ellipse3D*](Ellipse3D.md) |  |
| `AddByCenterRadiusNormal(CenterX As Double, CenterY As Double, CenterZ As Double, DirNormalX As Double, DirNormalY As Double, DirNormalZ As Double, Radius As Double)` | [Ellipse3D*](Ellipse3D.md) |  |
| `AddMultiple(NumberOfEllipses As Long, p3DEllipsesDataArray As SAFEARRAY(Double)*, [in,out] arrEllipses As SAFEARRAY(Object)*)` | `void` | Creates multiple 3d Ellipses. |
