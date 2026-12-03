<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeConstraint

## GenerativeConstraint

*dispinterface* · `{BADD6EF5-A3A4-476F-B1FF-3E4351FBE484}`

Generative Design constraint object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `IsValid` | `Boolean` | read-only | Returns true if the constraint is valid. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Suppress` | `Boolean` | read/write | Whether or not the constraint is suppressed from participating in the study. |
| `MaterialOffset` | `Double` | read/write | The amount of material to preserve around the constraint geometries. |
| `Color` | `Long` | read/write | The color used to display the constraint. |
| `Visible` | `Boolean` | read/write | Whether or not the constraint is displayed. |
| `ConstraintType` | [GenerativeConstraintTypeConstants](enums.md#generativeconstrainttypeconstants) | read-only | The type of the constraint. For example - Fixed, Pinned, etc. |
| `GeometryCount` | `Long` | read-only | Returns the number of constraint geometries. |
| `DisplacementDirectionType` *(hidden)* | [GenerativeDirectionTypeConstants](enums.md#generativedirectiontypeconstants) | read-only | Returns the direction type for a displacement constraint. Only applies to Displacement constraints. |
| `MaxDisplacementDirectionType` *(hidden)* | [GenerativeDirectionTypeConstants](enums.md#generativedirectiontypeconstants) | read-only | Returns the direction type for a Maximum Displacement constraint. Only applies to Maximum Displacement constraints. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `GetGeometries([out] Geometries As SAFEARRAY(Object)*)` | `void` | Returns the geometries that are affected by the constraint. |
| `SetGeometries(Geometries As SAFEARRAY(Object)*)` | `void` | Sets the geometries that are affected by the constraint. |
| `SetDisplacementNormalToFace(Distance As Double)` *(hidden)* | `void` | Sets the displacement value for a constraint normal to a face. Only applies to Displacement constraints. |
| `GetDisplacementNormalToFace([out] Distance As Double*)` *(hidden)* | `void` | Returns the displacement value for a constraint normal to a face. Only applies to Displacement constraints. |
| `SetDisplacementAlongVector(Distance As Double, DirectionX As Double, DirectionY As Double, DirectionZ As Double)` *(hidden)* | `void` | Sets the displacement value for a constraint along a vector. Only applies to Displacement constraints. |
| `GetDisplacementAlongVector([out] Distance As Double*, [out] DirectionX As Double*, [out] DirectionY As Double*, [out] DirectionZ As Double*)` *(hidden)* | `void` | Returns the displacement value for a constraint along a vector. Only applies to Displacement constraints. |
| `SetDisplacementByXYZComponents(x As Double, y As Double, z As Double)` *(hidden)* | `void` | Sets the displacement value for a constraint using X, Y, Z component values. Only applies to Displacement constraints. |
| `GetDisplacementByXYZComponents([out] x As Double*, [out] y As Double*, [out] z As Double*)` *(hidden)* | `void` | Returns the displacement value for a constraint using X, Y, Z component values. Only applies to Displacement constraints. |
| `Duplicate()` | [GenerativeConstraint*](GenerativeConstraint.md) | Creates a duplicate copy of the Generative Design constraint. |
| `SetMaxDisplacementAbsoluteMagnitude(Magnitude As Double)` *(hidden)* | `void` | Sets the Maximum Displacement value for a Absolute magnitude direction type constraint. Only applies to Maximum Displacement constraints. |
| `GetMaxDisplacementAbsoluteMagnitude([out] Magnitude As Double*)` *(hidden)* | `void` | Returns the Maximum Displacement value for a Absolute magnitude direction type constraint. Only applies to Maximum Displacement constraints. |
| `SetMaxDisplacementAlongXAxis(Magnitude As Double, DirectionX As Double, DirectionY As Double, DirectionZ As Double)` *(hidden)* | `void` | Sets the Maximum Displacement value for a constraint along X-axis. Only applies to Maximum Displacement constraints. |
| `GetMaxDisplacementAlongXAxis([out] Magnitude As Double*, [out] DirectionX As Double*, [out] DirectionY As Double*, [out] DirectionZ As Double*)` *(hidden)* | `void` | Returns the Maximum Displacement value for a constraint along X-axis. Only applies to Maximum Displacement constraints. |
| `SetMaxDisplacementAlongYAxis(Magnitude As Double, DirectionX As Double, DirectionY As Double, DirectionZ As Double)` *(hidden)* | `void` | Sets the Maximum Displacement value for a constraint along Y-axis. Only applies to Maximum Displacement constraints. |
| `GetMaxDisplacementAlongYAxis([out] Magnitude As Double*, [out] DirectionX As Double*, [out] DirectionY As Double*, [out] DirectionZ As Double*)` *(hidden)* | `void` | Returns the Maximum Displacement value for a constraint along Y-axis. Only applies to Maximum Displacement constraints. |
| `SetMaxDisplacementAlongZAxis(Magnitude As Double, DirectionX As Double, DirectionY As Double, DirectionZ As Double)` *(hidden)* | `void` | Sets the Maximum Displacement value for a constraint along Z-axis. Only applies to Maximum Displacement constraints. |
| `GetMaxDisplacementAlongZAxis([out] Magnitude As Double*, [out] DirectionX As Double*, [out] DirectionY As Double*, [out] DirectionZ As Double*)` *(hidden)* | `void` | Returns the Maximum Displacement value for a constraint along Z-axis. Only applies to Maximum Displacement constraints. |
| `SetMaxDisplacementPoint(DirectionX As Double, DirectionY As Double, DirectionZ As Double)` *(hidden)* | `void` | Sets the user-defined point to apply a Maximum Displacement on selected face. Only applies to Maximum Displacement constraints. |
| `GetMaxDisplacementPoint([out] DirectionX As Double*, [out] DirectionY As Double*, [out] DirectionZ As Double*)` *(hidden)* | `void` | Returns the point at which a Maximum Displacement constraint. Only applies to Maximum Displacement constraints. |
