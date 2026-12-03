<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / SegmentRadiusRelation3d

## SegmentRadiusRelation3d

*dispinterface* · `{A02DD114-7C20-11D3-A3F4-0004AC96977F}`

Represents a relationship for which a specified radius is maintained for a constrained element.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Status` | [SegmentRelation3dStatusConstants](enums.md#segmentrelation3dstatusconstants) | read-only | Returns the status of the specified object. |
| `Radius` | `Double` | read/write | Returns the radius of the referenced object. |
| `ArcSegment` | [ArcSegment*](ArcSegment.md) | read-only | Returns the ArcSegment object for the referenced SegmentRadiusRelation3d object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Dimension` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select(Replace As Boolean)` | `void` | Selects the referenced object in the active window. |
| `GetElement1([out] Element1 As Object*, [out] Type As ObjectType*, [out] GeometryType As SegmentRelation3dGeometryConstants*)` | `void` |  |
