<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Constraint

## Constraint

*dispinterface* · `{428D9E89-F10B-4603-AB90-C0B542D94B80}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Type` | [ConstraintTypeConstants](enums.md#constrainttypeconstants) | read-only |  |
| `index` | `Long` | read-only |  |
| `GeometryCount` | `Long` | read-only |  |
| `OffsetValue` | `Double` | read-only |  |
| `Suppress` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` |  |
| `GetGeometries([in,out] Geometries As SAFEARRAY(IUnknown)*)` | `void` |  |
| `IsSatisfied()` | `Boolean` |  |
| `EditOffsetValueByDirection(OffsetValue As Double, [OffsetEditDirectionConstant As Variant])` | `void` | Edit offset value by directional constant (OPT) - seEditSourceFace (default), seEditTargetFace or seEditSymmetric. |
| `EditOffsetValueByFace(OffsetValue As Double, FaceToMove As Object)` | `void` | Edit offset value by source face or target face. |
