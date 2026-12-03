<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ReferencePointClouds

## ReferencePointClouds

*dispinterface* · `{A3965151-111B-4004-902A-722A831C210C}`

Represents a collection of ReferencePointCloud objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [ReferencePointCloud*](ReferencePointCloud.md) | The items in a collection. |
| `AddPointCloud([PointCloudFile As String], [PointCloudDensity As Variant], [OverrideColor As Variant], [AutoCenter As Variant], [PointSize As Variant], [Cache As Variant])` | [ReferencePointCloud*](ReferencePointCloud.md) | Adds a ReferencePointCloud object using the specified file and optional parameters |
| `ClearCache()` | `void` | Clears the reference point cloud cache. |
