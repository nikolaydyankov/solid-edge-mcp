<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / SegmentDistanceRelation3d

## SegmentDistanceRelation3d

*dispinterface* · `{58E959DE-07D0-11D3-986A-0060B0C335A5}`

Represents a relationship for which the distance between constrained elements is maintained.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Status` | [SegmentRelation3dStatusConstants](enums.md#segmentrelation3dstatusconstants) | read-only | Returns the status of the specified object. |
| `Distance` | `Double` | read/write | Sets and returns the constraint distance for the referenced SegmentDistanceRelation3d object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `DistanceType` | [SegmentRelation3dDistanceConstants](enums.md#segmentrelation3ddistanceconstants) | read-only |  |
| `Dimension` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select(Replace As Boolean)` | `void` | Selects the referenced object in the active window. |
| `GetElement1([out] Element1 As Object*, [out] Type As ObjectType*, [out] GeometryType As SegmentRelation3dGeometryConstants*)` | `void` | Returns the first of the two elements constrained by the referenced SegmentDirectionRelation3d object. |
| `GetElement2([out] Element2 As Object*, [out] Type As ObjectType*, [out] GeometryType As SegmentRelation3dGeometryConstants*)` | `void` | Returns the second of the two elements constrained by the referenced SegmentDirectionRelation3d object. |
| `GetElement3([out] Element3 As Object*, [out] Type As ObjectType*, [out] GeometryType As SegmentRelation3dGeometryConstants*)` | `void` |  |
