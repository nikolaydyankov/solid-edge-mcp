<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Rounds

## Rounds

*dispinterface* · `{D972B91A-A413-11CE-818E-0800363A1E02}`

A collection of Round objects.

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
| `Item(index As Variant)` | [Round*](Round.md) | The items in a collection. |
| `Add(NumberOfEdgeSets As Long, EdgeSetArray As Variant, RadiusArray As Variant, [RollAcrossTangentEdges As Variant], [RollOrCapAcrossSharpEdges As Variant], [RollAlongBlendEdges As Variant], [ApplyVertexBlends As Variant])` | [Round*](Round.md) | Adds an occurrence of the referenced object. |
| `AddVariable(NumberOfEdgeSets As Long, EdgeSetArray As SAFEARRAY(Object)*, NumberOfVertices As Long, VertexArray As SAFEARRAY(Object)*, VertexRadiusArray As SAFEARRAY(Double)*, [RollAcrossTangentEdges As Variant], [RollOrCapAcrossSharpEdges As Variant], [RollAlongBlendEdges As Variant], [ApplyVertexBlends As Variant])` | [Round*](Round.md) | Adds a variable-radius Round feature. |
| `AddBlend(NumberOfSelectSets As Long, SelectSetArray As Variant, RadiusArray As Variant, [RollOnSetArray As Variant], [TangentHoldLineArray As Variant], [UseFullRadius As Variant])` | [Round*](Round.md) | Creates a blend between edges, faces, or a combination of the two. |
| `AddSurfaceBlend(LeftWallFace As Object, LeftFaceSide As FeaturePropertyConstants, RightWallFace As Object, RightFaceSide As FeaturePropertyConstants, Radius As Double, TrimInput As Boolean, TrimOutput As Boolean, [RollOnSet As Variant], [TangentHoldLine As Variant], [UseFullRadius As Variant], [BlendShapeType As Variant], [BlendShapeValue As Variant])` | [Round*](Round.md) | Creates a blend between 2 faces of construction surfaces. |
