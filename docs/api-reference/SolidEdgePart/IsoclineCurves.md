<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / IsoclineCurves

## IsoclineCurves

*dispinterface* · hidden · `{E89818F8-B652-4B7E-AE30-2693E4B4E545}`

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
| `Item(index As Variant)` | [IsoclineCurve*](IsoclineCurve.md) | Get the constraints object from Isocline Curves |
| `Add(NumberofEntities As Long, pFaces As SAFEARRAY(Object)*, pIsoclinePlane As Object, eIsoDirection As IsoclineDirectionConstants, dIsoclineAngle As Double)` | `Object` | Add an Isocline Curve |
