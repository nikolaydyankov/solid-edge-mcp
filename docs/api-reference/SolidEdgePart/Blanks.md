<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Blanks

## Blanks

*dispinterface* · `{0ED448D8-9835-44BF-9FE3-0DB14B43304B}`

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
| `Item(index As Variant)` | [Blank*](Blank.md) | Returns item of the Blank collection |
| `Add(nNumFaces As Int, FaceArray As SAFEARRAY(Object)*, DrawDirectionX As Double, DrawDirectionY As Double, DrawDirectionZ As Double, Thickness As Double, HardeningCoefficient As Double, StrengthCoefficient As Double, AccuracyFactor As Int, offsetDistance As Double, RemoveLoops As Boolean)` | [Blank*](Blank.md) | Adds Blank feature |
