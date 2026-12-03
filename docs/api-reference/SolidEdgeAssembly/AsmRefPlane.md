<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AsmRefPlane

## AsmRefPlane

*dispinterface* · `{AA0C3292-667E-11D3-AED8-00500471C49E}`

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
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](../SolidEdgePart/enums.md#featurestatusconstants) | read-only | Get Status |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `ParentRelations` | `SAFEARRAY(Object)` | read-only | Returns an array of dispatch pointers to the reference plane's parent relations. |
| `TangentAngle` | `Double` | read/write | Gets or sets the angle which is tangent to surface.Throws invalid arguments exception if the plane is not tangential. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetNormal([in,out] Normal As SAFEARRAY(Double)*)` | `void` | Returns unit ectors that are normal to the surface at a specified point. |
| `GetRootPoint([in,out] RootPoint As SAFEARRAY(Double)*)` | `void` | Returns the coordinates of a point that is on the referenced object. |
| `GetReferenceDirection([in,out] RefDir As SAFEARRAY(Double)*)` | `void` | Returns a unit vector that defines the orientation of the referenced object. |
| `ResizeRefPlaneByDirDist(bAlongX As Boolean, idx As Int, dist As Double)` | `void` | Resize plane's lower (idx=0) or upper (idx=1) boundary along x (bAlongX=TRUE) or y direction by given distance. |
| `AutoResizeRefPlane()` | `void` | Auto Resize plane to its parent or sketch size. |
| `Delete()` | `void` | Deletes the referenced object. |
