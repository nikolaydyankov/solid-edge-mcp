<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDPLine

## _IDMDPLine

*interface* · hidden · `{B0576D44-665C-418A-B882-6EE8C696F7A3}`

Describes a Poly Line in 3-D space.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetPLineData([out] PointsCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [out] Closed As Boolean*, [out] BaseParameter As Double*)` | `void` | Returns the poly line geometry of the referenced Poly Line object. |
| `GetPoints([out] PointsCount As Long*, [in,out] Points As SAFEARRAY(Double)*)` | `void` | Returns the defining the poly line geometry of the referenced Poly Line object. |
| `GetClosed([out] Closed As Boolean*)` | `void` | Returns if the poly line geometry of the referenced Poly Line object is closed. |
| `GetBaseParameter([out] BaseParameter As Double*)` | `void` | Returns the base parameter of the poly line geometry of the referenced Poly Line object. |
