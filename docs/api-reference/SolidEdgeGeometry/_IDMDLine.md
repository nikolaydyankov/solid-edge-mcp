<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDLine

## _IDMDLine

*interface* · hidden · `{09FCA084-DFBF-11D0-A275-080036C5ED02}`

Describes a Line in 3-D space.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetLineData([in,out] RootPoint As SAFEARRAY(Double)*, [in,out] DirectionVector As SAFEARRAY(Double)*)` | `void` | Returns the surface geometry data on the referenced Line object. |
| `GetRootPoint([in,out] RootPoint As SAFEARRAY(Double)*)` | `void` | Returns the coordinates of a point that is on the referenced object. |
| `GetVector([in,out] Vector As SAFEARRAY(Double)*)` | `void` | Returns the unit vector that points in the direction of the referenced line. |
