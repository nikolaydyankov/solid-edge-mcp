<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AsmTrimExtend

## AsmTrimExtend

*dispinterface* · `{12B91766-6A4E-4313-9CFB-8AF0BE1112AB}`

Trim Extend Occurance

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `WeldGapDistance` | `Double` | read/write | Trim Extend WeldGapDistance |
| `WeldGapEnabled` | `Boolean` | read/write | Trim Extend WeldGapEnabled |
| `CopingEnabled` | `Boolean` | read/write | Trim Extend CopingEnabled |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `EditTool(ToolsMembassy As SAFEARRAY(Object)*, [[out] enumForTrimExtendErrorCode As TrimExtendErrorCode*])` | `void` | Edit tool for trim extend |
| `EditTarget(TargetMembassy As Object, [[out] enumForTrimExtendErrorCode As TrimExtendErrorCode*])` | `void` | Edit target for trim extend |
