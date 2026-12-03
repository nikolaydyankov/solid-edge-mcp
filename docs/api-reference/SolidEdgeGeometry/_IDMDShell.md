<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDShell

## _IDMDShell

*interface* · hidden · `{09FCA06F-DFBF-11D0-A275-080036C5ED02}`

Represents a set of connected Faces.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Body` | `Object` | read-only | Returns the Body object for the referenced object. |
| `Edges` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `IsClosed` | `Boolean` | read-only | Returns a Boolean value to specify whether or not the start and end points of the referenced object are coincident. |
| `IsPointInside(Point As SAFEARRAY(Double)*)` | `Boolean` | read-only | Returns True if the specified point is unambiguously inside the volume enclosed by the referenced object. |
| `IsVoid` | `Boolean` | read-only | Specifies whether or not the referenced Shell encloses material. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `Volume` | `Double` | read-only | Indicates the volume of the referenced object in cubic meters. |
| `ID` | `Int` | read-only | Returns the Parasolid ID of the Shell. |
| `Tag` | `Int` | read-only | Returns the Tag of the Shell. |
| `Document` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `GetExactRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the exact range for the referenced object. |
| `GetNonStitchedEdges([out] NumEdgeCollections As Long*, [in,out] EdgeCollections As SAFEARRAY(Object)*)` | `void` |  |
