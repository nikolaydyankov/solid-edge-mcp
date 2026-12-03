<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AsmTrimExtendCollection

## AsmTrimExtendCollection

*dispinterface* · `{E0C853DC-2972-4F95-B451-2281B2D6637B}`

Trim Extend Collection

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
| `Item(index As Variant)` | [AsmTrimExtend*](AsmTrimExtend.md) | The items in a collection. |
| `CreateTrimExtend(ToolsMembassy As SAFEARRAY(Object)*, TargetMembassy As Object, [bIsCopingEnabled As Boolean], [bIsWeldGapEnabled As Boolean], [dWeldGapDistance As Double])` | [AsmTrimExtend*](AsmTrimExtend.md) | Create Trim Extend |
