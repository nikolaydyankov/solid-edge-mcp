<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Decal

## Decal

*dispinterface* · `{8EF8CC48-6BE6-4E55-952B-37A54E0E135A}`

Represents an occurrence of a user-defined Decal in a Part, Sheet Metal, or Assembly document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `DecalMappingType` | [DecalMappingType](enums.md#decalmappingtype) | read-only | Get the mapping type of the Decal. |
| `Image2d` | `Object` | read-only | Get the Image2d object for the Decal. |
| `Faces` | `SAFEARRAY(Object)` | read-only | Get the faces on which the decal is applied. |
| `Plane` | `Object` | read-only | Get the plane of the decal on which the decal is applied. |
| `OffsetX` | `Double` | read/write | Property for the X offset for a Decal which uses the label mapping type. |
| `OffsetY` | `Double` | read/write | Property for the Y offset for a Decal which uses the label mapping type. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `EditByPlanarProjection([Image As Variant], [NumFaces As Variant], [Faces As Variant])` | `void` | Edit a Decal to use the planar projection mapping type. |
| `EditByLabel([Image As Variant], [Face As Variant])` | `void` | Edit a Decal to use the label mapping type. |
| `SetOffset(OffsetX As Double, OffsetY As Double)` | `void` | Sets the OffsetX and OffsetY for a Decal which uses the label mapping type. |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetDecal As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
