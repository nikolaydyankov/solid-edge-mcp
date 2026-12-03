<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / SegmentRelations3d

## SegmentRelations3d

*dispinterface* · `{CDFBEC64-4628-11D4-B993-0004AC969177}`

Represents a collection of all relationships applied to tubing segments within an AssemblyDocument object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `AddSegmentDirection(Element1 As Object, SegmentGeometryType1 As SegmentRelation3dGeometryConstants, Element2 As Object, SegmentGeometryType2 As SegmentRelation3dGeometryConstants, SegmentDirectionType As SegmentRelation3dDirectionConstants)` | [SegmentDirectionRelation3d*](SegmentDirectionRelation3d.md) | Adds a SegmentDirectionRelation3d object to the referenced SegmentRelations3d collection. |
| `AddSegmentDistance(Element1 As Object, SegmentGeometryType1 As SegmentRelation3dGeometryConstants, Element2 As Object, SegmentGeometryType2 As SegmentRelation3dGeometryConstants, RefPlane As Object, SegmentDistanceType As SegmentRelation3dDistanceConstants, Distance As Double)` | [SegmentDistanceRelation3d*](SegmentDistanceRelation3d.md) | Adds a SegmentDistanceRelation3d object to the referenced SegmentRelations3d collection. |
| `AddSegmentRadius(Element As Object, Radius As Double)` | [SegmentRadiusRelation3d*](SegmentRadiusRelation3d.md) | Adds a SegmentRadiusRelation3d object to the referenced SegmentRelations3d collection. |
| `AddSegmentAngular(Element1 As Object, SegmentGeometryType1 As SegmentRelation3dGeometryConstants, Element2 As Object, SegmentGeometryType2 As SegmentRelation3dGeometryConstants, Angle As Double, vbSegAngleFromPositiveDir As Boolean, vbSegAngleToPositiveDir As Boolean, vbSegAngleCCW As Boolean)` | [SegmentAngularRelation3d*](SegmentAngularRelation3d.md) | Adds a SegmentAngularRelation3d to the referenced SegmentRelations3d collection. |
| `AddSegmentPoint(Element1 As Object, SegmentGeometryType1 As SegmentRelation3dGeometryConstants, Element2 As Object, SegmentGeometryType2 As SegmentRelation3dGeometryConstants)` | [SegmentPointRelation3d*](SegmentPointRelation3d.md) | Adds a SegmentPointRelation3d object to the referenced SegmentRelations3d collection. |
| `AddSegmentTangent(Element1 As Object, Element2 As Object)` | [SegmentTangentRelation3d*](SegmentTangentRelation3d.md) | Adds a SegmentTangentRelation3d object to the referenced collection. |
