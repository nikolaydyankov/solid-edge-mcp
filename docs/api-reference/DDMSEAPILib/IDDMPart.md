<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMPart

## IDDMPart

*dispinterface* · `{AE1C6E44-43D6-11D5-BFB4-009027DFCC3E}`

IDDMPart Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `name` | `String` | read/write | property Name |
| `type` | [DDMElementType](enums.md#ddmelementtype) | read-only | property Type |
| `id` | `Long` | read-only | property ID |
| `Suppressed` | `Long` | read/write | property Suppressed |
| `Valid` | `Long` | read-only | property Valid |
| `MaterialID` | `Long` | read/write | property MaterialID |
| `Connectors` | `Object` | read-only | property Connectors |
| `AttachedParts` | `Object` | read-only | property AttachedParts |
| `DensitySource` | [DDMPartParameterSource](enums.md#ddmpartparametersource) | read/write | property DensitySource |
| `Density` | `Double` | read/write | property Density |
| `CustomInertia` | `Long` | read/write | property InertiaSource |
| `MotionType` | [DDMPartMotionType](enums.md#ddmpartmotiontype) | read/write | property MotionType |
| `Attached` | `Long` | read-only | property Attached |
| `ParentPart` | `Object` | read-only | property ParentPart |
| `SourceObject` | `Object` | read-only | property SourceObject |
| `CustomMass` | `Long` | read/write | property CustomMass |
| `BearingSurfacesDefined` | `Long` | read-only | property BearingSurfacesDefined |
| `CanAutoGenerateBearingSurfaces` | `Long` | read-only | property CanAutoGenerateBearingSurfaces |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AttachToPart(IDDMPart As Object)` | `void` | method AttachToPart |
| `SetInitVelocities(vels As SAFEARRAY(Double)*)` | `void` | method SetInitVelocities |
| `GetInitVelocities(vels As SAFEARRAY(Double)*)` | `void` | method GetInitVelocities |
| `GetPosition(frame As Long, pos As SAFEARRAY(Double)*)` | `void` | method GetPosition |
| `GetInertia(inertia As SAFEARRAY(Double)*)` | `void` | method GetInertia |
| `GetInertialStateForFea(gra_accn As SAFEARRAY(Double)*, trans_vel As SAFEARRAY(Double)*, trans_accn As SAFEARRAY(Double)*, rot_vel As SAFEARRAY(Double)*, rot_accn As SAFEARRAY(Double)*, frame As Int)` | `void` | method GetInertialStateForFea |
| `SetTempInertia(inertia As SAFEARRAY(Double)*)` | `void` | method SetTempInertia |
| `SetInertia(inertia As SAFEARRAY(Double)*)` | `void` | method SetInertia |
| `AutoGenerateBearingSurfaces()` | `void` | method AutoGenerateBearingSurfaces |
| `GetAllMassProperties(inertia As SAFEARRAY(Double)*)` | `void` | method GetAllMassProperties |
