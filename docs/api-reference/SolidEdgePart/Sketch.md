<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Sketch

## Sketch

*dispinterface* · `{64BB0AAC-BD80-11D0-944D-080036D42202}`

Represents an occurrence of a Sketch feature.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Profiles` | [Profiles*](Profiles.md) | read-only | Returns the Profiles collection object. |
| `IsUnderDefined` | `Boolean` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `MirrorPlane` | `Object` | read/write |  |
| `MirrorSketch` | [Sketch*](Sketch.md) | read/write |  |
| `Style` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `ShowSketchColors` | `Boolean` | read/write | Specifies whether the sketch colors or the element colors are displayed for the referenced object. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Locked` | `Boolean` | read/write | Specifies whether or not the Sketch is locked as the active sketch. |
| `MergeWithCoplanarSketches` | `Boolean` | read/write | Specifies whether or not the Sketch merges with co-planar sketches. |
| `EnableRegions` | `Boolean` | read/write | Specifies whether or not the Sketch will display regions. |
| `MigrateGeometryAndDimensions` | `Boolean` | read/write | Specifies whether the sketch geometry will be migrated and moved to a used sketch when used to create a feature. |
| `Profile` | `Object` | read-only | Returns the Sketch's Profile object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `SketchRecomputeEvents` | [SketchRecomputeEvents*](../SolidEdgeFramework/SketchRecomputeEvents.md) | read-only | Returns the SketchRecomputeEvents object for the referenced ProfileSet/Sketch object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `GetLocalXAxis([out] OriginX As Double*, [out] OriginY As Double*, [out] AxisX As Double*, [out] AxisY As Double*)` | `void` | Gets the Sketch's grid axis. |
| `SetLocalXAxis(OriginX As Double, OriginY As Double, AxisX As Double, AxisY As Double)` | `void` | Sets the Sketch's grid axis. |
| `GetMatrix([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the transformation matrix. |
| `GetRegionBody()` | `Object` | Gets the non-sync region body, currently, associated with the Sketch. |
