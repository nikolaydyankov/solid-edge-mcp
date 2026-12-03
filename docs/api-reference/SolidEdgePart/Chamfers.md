<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Chamfers

## Chamfers

*dispinterface* · `{35A292A8-B541-11CE-819B-0800363A1E02}`

A collection of Chamfer objects.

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
| `Item(index As Variant)` | [Chamfer*](Chamfer.md) | The items in a collection. |
| `AddEqualSetback(NumberOfEdgeSets As Long, EdgeSetArray As Variant, SetbackDistance As Double)` | [Chamfer*](Chamfer.md) | Creates one or more Chamfer objects from an array of edge sets. |
| `AddUnequalSetback(ReferenceFace As Object, NumberOfEdgeSets As Long, EdgeSetArray As Variant, SetbackDistance1 As Double, SetbackDistance2 As Double)` | [Chamfer*](Chamfer.md) | Creates one or more Chamfer objects of unequal setback distances. |
| `AddSetbackAngle(ReferenceFace As Object, NumberOfEdgeSets As Long, EdgeSetArray As Variant, SetbackDistance As Double, Angle As Double)` | [Chamfer*](Chamfer.md) | Creates one or more Chamfer objects at a specified angle. |
| `RecognizeAndCreateChamfers([out] NumberOfChamferChains As Long*, [in,out] ChamferChains As SAFEARRAY(Object)*, [RecognitionBody As Object], [NumberofRequiredChmafersFaces As Long], [RequiredChmafersFacesArray As SAFEARRAY(Object)*])` | `void` | Recognizes and Creates the Synchronous Chamfers in model. |
