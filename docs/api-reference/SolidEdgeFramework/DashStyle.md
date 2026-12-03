<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DashStyle

## DashStyle

*dispinterface* · `{7BB29E6A-123B-4F55-BED8-3B553B82869C}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write |  |
| `Units` | `Long` | read/write |  |
| `DashGapCount` | `Long` | read-only |  |
| `Center` | `Boolean` | read/write |  |
| `PercentStartEndDash` | `Double` | read/write |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetDashGap(nCount As Long, dDashGap As SAFEARRAY(Double)*)` | `void` |  |
| `GetDashGap([out] pnCount As Long*, [out] dDashGap As SAFEARRAY(Double)*)` | `void` |  |
