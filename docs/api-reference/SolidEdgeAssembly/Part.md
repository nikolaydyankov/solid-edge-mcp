<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Part

## Part

*dispinterface* · hidden · `{AD1C9C00-4A6F-11CE-951A-08003601BE52}`

An instance of a part or subassembly within an assembly.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `PartFileName` | `String` | read-only | Returns the name of the data file for the PartDocument object of the active part. |
| `PartDocument` | `Object` | read-only | Returns the PartDocument object for the active Part. |
| `ReferenceOnly` | `Boolean` | read/write | Returns the 'reference-only' state of the active Part. |
| `Subassembly` | `Boolean` | read-only | Returns True if the referenced object is a subassembly. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | A member of the ObjectType constant set. |
| `Quantity` | `Long` | read/write | Returns the number of occurrences of the referenced object. |
| `Visible` | `Boolean` | read/write | Controls the display of the referenced object. |
| `Locatable` | `Boolean` | read/write | Sets and returns the referenced object's locatable state. |
| `Status` | [PartStatusConstants](enums.md#partstatusconstants) | read-only | Returns the status (a member of the PartStatusConstants constant set) of the referenced Part. |
| `Relations3d` | `Object` | read-only | Returns a collection of Relations3d objects for the referenced Part. |
| `IncludeInBom` | `Boolean` | read/write | Controls whether or not the referenced part is included in reports. |
| `DisplayInDrawings` | `Boolean` | read/write | Controls whether or not the referenced part or assembly is visible in the draft environment. |
| `DisplayInSubAssembly` | `Boolean` | read/write | Specifies whether the referenced Part is shown or hidden when this assembly is inserted into another assembly. |
| `IncludeInPhysicalProperties` | `Boolean` | read/write | Controls whether or not the referenced Part is included in physical property calculations. |
| `IsForeign` | `Boolean` | read-only | Specifies whether or not the referenced Part orginated from an application other than Solid Edge. |
| `Style` | `String` | read/write | Returns the style for the referenced object. |
| `FaceStyle` | `Object` | read/write | Sets and returns the FaceStyle object for the referenced Occurrence. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select(Replace As Boolean)` | `void` | Selects the referenced object in the active window. |
| `PutTransform(OriginX As Double, OriginY As Double, OriginZ As Double, AngleX As Double, AngleY As Double, AngleZ As Double)` | `void` | Sets the current location and orientation of the referenced object. |
| `GetTransform([out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*, [out] AngleX As Double*, [out] AngleY As Double*, [out] AngleZ As Double*)` | `void` | Returns the current location and orientation of the referenced object. |
| `PutOrigin(OriginX As Double, OriginY As Double, OriginZ As Double)` | `void` | Sets a new origin for the referenced object. |
| `GetOrigin([out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*)` | `void` | Returns the origin for the referenced object. |
| `Move(DeltaX As Double, DeltaY As Double, DeltaZ As Double)` | `void` | Moves the referenced object. |
| `Rotate(AxisX1 As Double, AxisY1 As Double, AxisZ1 As Double, AxisX2 As Double, AxisY2 As Double, AxisZ2 As Double, Angle As Double)` | `void` | Rotates the referenced object. |
| `PutMatrix(Matrix As SAFEARRAY(Double)*, Replace As Boolean)` | `void` | Sets the transformation matrix for the referenced part. |
| `GetMatrix([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the transformation matrix for the referenced part. |
| `Replace(NewPartFileName As String, ReplaceAll As Boolean)` | `void` | Replaces the referenced file with a new file. |
| `MakeWritable()` | `void` | Sets the referenced part or subassembly to allow changes to be written to the file. |
