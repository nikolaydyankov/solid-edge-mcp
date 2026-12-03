<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldRounds

## WeldRounds

*dispinterface* · `{8EA505E5-6332-11D4-BB39-00C04F79BEA5}`

Represents a collection of WeldRound objects.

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
| `Item(index As Variant)` | [WeldRound*](WeldRound.md) | The items in a collection. |
| `Add(NumberOfEdgeSets As Long, EdgeSetArray As SAFEARRAY(Object)*, RadiusArray As SAFEARRAY(Double)*, [RollAcrossTangentEdges As Variant], [RollOrCapAcrossSharpEdges As Variant], [RollAlongBlendEdges As Variant], [ApplyVertexBlends As Variant])` | [WeldRound*](WeldRound.md) | Adds an occurrence of the referenced object. |
| `AddVariable(NumberOfEdgeSets As Long, EdgeSetArray As SAFEARRAY(Object)*, NumberOfVertices As Long, VertexArray As SAFEARRAY(Object)*, VertexRadiusArray As SAFEARRAY(Double)*, [RollAcrossTangentEdges As Variant], [RollOrCapAcrossSharpEdges As Variant], [RollAlongBlendEdges As Variant], [ApplyVertexBlends As Variant])` | [WeldRound*](WeldRound.md) | Adds a variable-radius Round feature. |
| `AddBlend(NumberOfSelectSets As Long, SelectSetArray As SAFEARRAY(Object)*, RadiusArray As SAFEARRAY(Double)*, [RollOnSetArray As Variant], [TangentHoldLineArray As Variant], [UseFullRadius As Variant])` | [WeldRound*](WeldRound.md) | Creates a blend between edges, faces, or a combination of the two. |
