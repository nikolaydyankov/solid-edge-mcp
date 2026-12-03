<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BlankSurfaces

## BlankSurfaces

*dispinterface* · `{FAA9DAE4-1766-412B-92A0-84989BE8B796}`

Blanks collection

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
| `Item(index As Variant)` | [BlankSurface*](BlankSurface.md) | Returns item of the Blank collection |
| `Add(nNumFaces As Int, FaceArray As SAFEARRAY(Object)*, DrawDirectionX As Double, DrawDirectionY As Double, DrawDirectionZ As Double, HardeningCoefficient As Double, StrengthCoefficient As Double, AccuracyFactor As Int, RemoveLoops As Boolean)` | [BlankSurface*](BlankSurface.md) | Adds Blank feature |
