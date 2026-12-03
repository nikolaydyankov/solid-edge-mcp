<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Lines3D

## Lines3D

*dispinterface* · `{3811BDEE-2F25-4717-82B3-8891B59108E0}`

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
| `Item(index As Variant)` | [Line3D*](Line3D.md) |  |
| `Add(Startx As Double, Starty As Double, Startz As Double, Endx As Double, Endy As Double, Endz As Double)` | [Line3D*](Line3D.md) |  |
| `CreateRectangle(dWidth As Double, dHeight As Double, dCentrexpos As Double, dCentreypos As Double, dCentrezpos As Double, dPlaneNormalxpos As Double, dPlaneNormalypos As Double, dPlaneNormalzpos As Double, dPlaneUDirxpos As Double, dPlaneUDirypos As Double, dPlaneUDirzpos As Double, [out] Line3D As SAFEARRAY(Object)*)` | `void` |  |
| `AddMultiple(NumberOfLines As Long, p3DLinesDataArray As SAFEARRAY(Double)*, [in,out] arrLines As SAFEARRAY(Object)*)` | `void` | Creates multiple 3d Lines. |
