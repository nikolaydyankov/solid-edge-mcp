<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Constraints

## Constraints

*dispinterface* · `{AC4AC2AE-A9EA-41E5-BBF0-2E6B70B1A4EB}`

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
| `Item(index As Variant)` | [Constraint*](Constraint.md) |  |
| `Add(NumberOfSourceGeometries As Long, SourceGeometries As SAFEARRAY(Object)*, TargetGeometry As Object, ConstraintType As ConstraintTypeConstants, SolveType As SolveTypeConstants, SeedOption As SeedOptionConstants)` | [Constraint*](Constraint.md) |  |
| `AddOffset(NumberOfSourceGeometries As Long, SourceGeometries As SAFEARRAY(Object)*, TargetGeometry As Object, OffsetValue As Double, SolveType As SolveTypeConstants)` *(hidden)* | [Constraint*](Constraint.md) |  |
| `AddHorizontalVertical(FaceGeometry As Object, RefPlane As Object, RefAxis As Object, bHorizontal As Boolean)` | [Constraint*](Constraint.md) | Make a planar face Horizontal/Vertical. |
| `AddHorizontalVerticalAlignment(SourceKeyPoint As Object, TargetKeyPoint As Object, RefPlane As Object, RefAxis As Object, bHorizontal As Boolean)` | [Constraint*](Constraint.md) | Create Horizontal/Vertical relation between two key points. |
| `AddOffsetEx(SourceGeometry As Object, TargetGeometry As Object, SolveType As SolveTypeConstants, [OffsetValue As Variant])` | [Constraint*](Constraint.md) | Creates an Offset relation between source and target faces and optionally updates the value. |
