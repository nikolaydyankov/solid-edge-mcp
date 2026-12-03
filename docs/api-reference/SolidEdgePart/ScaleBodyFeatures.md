<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ScaleBodyFeatures

## ScaleBodyFeatures

*dispinterface* · `{43AEEC19-5EF3-4837-A7B7-C8B6098A1493}`

Return Scale body collection.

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
| `Item(index As Variant)` | [ScaleBodyFeature*](ScaleBodyFeature.md) | Returns item of the Scale body collection. |
| `Add(NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*, dXValue As Double, dYValue As Double, dZValue As Double, [RefKeyPoint As Object])` | [ScaleBodyFeature*](ScaleBodyFeature.md) | Creates Scale body feature. |
