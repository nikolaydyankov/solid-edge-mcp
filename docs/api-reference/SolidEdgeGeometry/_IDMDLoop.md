<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDLoop

## _IDMDLoop

*interface* · hidden · `{09FCA078-DFBF-11D0-A275-080036C5ED02}`

Represents a closed contour on a given Face.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Edges` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `EdgeUses` | `Object` | read-only | Returns a collection of EdgeUse objects for the referenced Loop. |
| `Face` | `Object` | read-only | Returns the Face object for the referenced Loop object. |
| `IsOuterLoop` | `Boolean` | read-only | Returns True if the referenced object is an outer loop. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `ID` | `Int` | read-only | Returns the Parasolid ID of the Loop. |
| `Tag` | `Int` | read-only | Returns the Parasolid Tag of the Loop. |
| `Body` | `Object` | read-only | Returns the Body of the Loop. |
| `Vertices` | `Object` | read-only | Returns the vertices that are bounded by the current Loop. |
| `Document` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `GetExactRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the exact range for the referenced object. |
