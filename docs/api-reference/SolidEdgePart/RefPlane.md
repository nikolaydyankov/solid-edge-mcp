<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RefPlane

## RefPlane

*dispinterface* · `{2BAE0540-35FE-11CE-B307-0800363A1E02}`

A planar object that provides a flat surface on which to create a profile within profile-based features.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Global` | `Boolean` | read-only | Specifies whether or not the referenced object is a global reference plane. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Style` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `TangentAngle` | `Double` | read/write | Gets or sets the angle which is tangent to surface.Throws invalid arguments exception if the plane is not tangential. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `ParentPlane` | `Object` | read-only |  |
| `RefPlaneType` | `Double` | read-only |  |
| `PivotLine` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetNormal([in,out] Normal As SAFEARRAY(Double)*)` | `void` | Returns unit ectors that are normal to the surface at a specified point. |
| `GetRootPoint([in,out] RootPoint As SAFEARRAY(Double)*)` | `void` | Returns the coordinates of a point that is on the referenced object. |
| `GetReferenceDirection([in,out] RefDir As SAFEARRAY(Double)*)` | `void` | Returns a unit vector that defines the orientation of the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `Delete()` | `void` | Deletes the referenced object. |
| `ResizeRefPlaneByDirDist(bAlongX As Boolean, idx As Int, dist As Double)` | `void` | Resize plane's lower (idx=0) or upper (idx=1) boundary along x (bAlongX=TRUE) or y direction by given distance. |
| `AutoResizeRefPlane()` | `void` | Auto Resize plane to its parent or sketch size. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `GetParentPlaneIDs([out] BodyID As Int*, [out] PKID As Int*)` | `void` |  |
