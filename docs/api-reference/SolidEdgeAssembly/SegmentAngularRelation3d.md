<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / SegmentAngularRelation3d

## SegmentAngularRelation3d

*dispinterface* · `{8F85534C-36FC-11D4-A420-0004AC96977F}`

Represents an occurrence of an Segment Angular constraint in an Assembly document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Status` | [SegmentRelation3dStatusConstants](enums.md#segmentrelation3dstatusconstants) | read-only | Returns the status of the specified object. |
| `Angle` | `Double` | read/write | Sets and returns the angular rotation of the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `AngleFromPositiveDirection` | `Boolean` | read-only |  |
| `AngleToPositiveDirection` | `Boolean` | read-only |  |
| `AngleCounterclockwise` | `Boolean` | read-only |  |
| `Dimension` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select(Replace As Boolean)` | `void` | Selects the referenced object in the active window. |
| `GetElement1([out] Element1 As Object*, [out] Type As ObjectType*, [out] GeometryType As SegmentRelation3dGeometryConstants*)` | `void` | Returns the first of the two elements constrained by the referenced SegmentDirectionRelation3d object. |
| `GetElement2([out] Element2 As Object*, [out] Type As ObjectType*, [out] GeometryType As SegmentRelation3dGeometryConstants*)` | `void` | Returns the second of the two elements constrained by the referenced SegmentDirectionRelation3d object. |
