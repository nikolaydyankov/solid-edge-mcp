<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Blends

## Blends

*dispinterface* · `{0CF20B1B-5842-4B6E-B31C-875CD471F7CF}`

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
| `Item(index As Variant)` | [Blend*](Blend.md) | The items in a collection. |
| `Add(NumberOfSelectSets As Long, SelectSetArray As Variant, RadiusArray As Variant, [RollOnSetArray As Variant], [TangentHoldLineArray As Variant], [UseFullRadius As Variant])` | [Blend*](Blend.md) | Adds an occurrence of the referenced object. |
| `AddVariable(NumberOfEdgeSets As Long, EdgeSetArray As SAFEARRAY(Object)*, NumberOfVertices As Long, VertexArray As SAFEARRAY(Object)*, VertexRadiusArray As SAFEARRAY(Double)*, [RollAcrossTangentEdges As Variant], [RollOrCapAcrossSharpEdges As Variant], [RollAlongBlendEdges As Variant], [ApplyVertexBlends As Variant])` | [Blend*](Blend.md) |  |
| `AddSurfaceBlend(LeftWallFace As Object, LeftFaceSide As FeaturePropertyConstants, RightWallFace As Object, RightFaceSide As FeaturePropertyConstants, Radius As Double, TrimInput As Boolean, TrimOutput As Boolean, [RollOnSet As Variant], [TangentHoldLine As Variant], [UseFullRadius As Variant], [BlendShapeType As Variant], [BlendShapeValue As Variant])` | [Blend*](Blend.md) |  |
