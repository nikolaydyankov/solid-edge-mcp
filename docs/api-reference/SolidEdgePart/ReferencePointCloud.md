<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ReferencePointCloud

## ReferencePointCloud

*dispinterface* · `{95623453-B895-43BD-8D1B-66827B6FF700}`

Represents an occurrence of a ReferencePointCloud in an Assembly document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `PointCloudFile` | `String` | read-only | Retrieves the name of the ReferencePointCloud file. |
| `Density` | [ReferencePointCloudDensity](enums.md#referencepointclouddensity) | read/write | Property that specifies the density of points in the ReferencePointCloud. |
| `DisplayColors` | `Boolean` | read/write | Property that specifies whether the colors of the point cloud file are to be shown in the ReferencePointCloud. |
| `Color` | `Long` | read/write | Property that specifies the override color that may be used in the ReferencePointCloud, used only when DisplayColors is false. |
| `Visible` | `Boolean` | read/write | Property that specifies the visibility of the ReferencePointCloud. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `GeneratedName` | `String` | read-only | Property that returns the initial name for the ReferencePointCloud. |
| `PointSize` | `Single` | read/write | Property that specifies the point size of the points in the ReferencePointCloud. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `EditPointCloud([PointCloudFile As Variant], [PointCloudDensity As Variant], [OverrideColor As Variant], [AutoCenter As Variant], [PointSize As Variant], [Cache As Variant])` | `void` | Edits the definition of the point cloud. |
