<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Sketch3DRelations

## Sketch3DRelations

*dispinterface* · `{18F3E3A8-5E3C-4821-9392-7F5EAF375371}`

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
| `Item(index As Variant)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddConnect(Object1 As Object, ElemType1 As Sketch3DKeypointType, Object2 As Object, ElemType2 As Sketch3DKeypointType)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddConcentric(Object1 As Object, Object2 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddCoaxial(Object1 As Object, Object2 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddCollinear(Object1 As Object, Object2 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddTangent(Object1 As Object, Object2 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddPerpendicular(Object1 As Object, Object2 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddParallel(Object1 As Object, Object2 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddEqual(Object1 As Object, Object2 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddOnPlane(Object1 As Object, Object2 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddHV(Object1 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddHVByRefPlane(Object1 As Object, RefPlane As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddHVByFace(Object1 As Object, Face As Object, RefAxis As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddHVByKeyPoint(Object1 As Object, ElemType1 As Sketch3DKeypointType, Object2 As Object, ElemType2 As Sketch3DKeypointType)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddHVByKeyPointByPlane(Object1 As Object, ElemType1 As Sketch3DKeypointType, Object2 As Object, ElemType2 As Sketch3DKeypointType, RefPlane As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddHVByKeyPointByFace(Object1 As Object, ElemType1 As Sketch3DKeypointType, Object2 As Object, ElemType2 As Sketch3DKeypointType, Face As Object, RefAxis As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddLock(Object1 As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddRigidSet(Objects As SAFEARRAY(Object)*)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
| `AddSymmetric(Object1 As Object, Object2 As Object, RefPlane As Object)` | [Sketch3DRelation*](Sketch3DRelation.md) |  |
