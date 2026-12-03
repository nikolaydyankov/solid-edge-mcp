<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Arcs3D

## Arcs3D

*dispinterface* · `{92E43CE4-827F-4FE3-9B3D-A7D6D3624DDC}`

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
| `Item(index As Variant)` | [Arc3D*](Arc3D.md) |  |
| `AddByStartEndCenterNormal(Startx As Double, Starty As Double, Startz As Double, Endx As Double, Endy As Double, Endz As Double, CenterX As Double, CenterY As Double, CenterZ As Double, NormalX As Double, NormalY As Double, NormalZ As Double, dRadius As Double)` | [Arc3D*](Arc3D.md) |  |
| `AddAsFillet(Obj1 As Object, Obj2 As Object, dRadius As Double, bNoTrim As Boolean)` | [Arc3D*](Arc3D.md) |  |
| `AddMultiple(NumberOfArcs As Long, p3DArcsDataArray As SAFEARRAY(Double)*, [in,out] arrArcs As SAFEARRAY(Object)*)` | `void` | Creates multiple 3d Arcs. |
