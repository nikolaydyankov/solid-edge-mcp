<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AutoSimplifyFeatures

## AutoSimplifyFeatures

*dispinterface* · `{6549C754-23F3-4D38-803B-00A502A45FA3}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Count` | `Long` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [AutoSimplifyFeature*](AutoSimplifyFeature.md) |  |
| `AddAutoSimplify(numInputs As Long, Occurrences As SAFEARRAY(Object)*, vbRemoveInternals As Boolean, BodyName As String, [out] ppAutoSimplifyFeature As AutoSimplifyFeature**)` | `void` | Add Auto-Simplify feature |
| `AddAutoSimplifyEx(numInputs As Long, Occurrences As SAFEARRAY(Object)*, vbRemoveInternals As Boolean, vbAdjustForNonManifoldConditions As Boolean, BodyName As String, [out] ppAutoSimplifyFeature As AutoSimplifyFeature**)` | `void` | Add Auto-Simplify feature |
