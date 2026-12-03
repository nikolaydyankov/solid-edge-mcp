<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / NormalToFaceProtrusions

## NormalToFaceProtrusions

*dispinterface* · `{2ECB2331-E80A-11D4-A5F2-00C04FA154F6}`

Represents a collection of NormalToFaceProtrusion objects.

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
| `Item(index As Variant)` | [NormalToFaceProtrusion*](NormalToFaceProtrusion.md) | The items in a collection. |
| `Add(NumberOfInputCurves As Long, InputCurvesSetArray As Variant, LongestCurveSide As FeaturePropertyConstants, offsetDistance As Double, FaceContainment As FeaturePropertyConstants)` | [NormalToFaceProtrusion*](NormalToFaceProtrusion.md) | Creates an instance of NormalToFaceProtrusion feature |
