<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeStudy

## GenerativeStudy

*dispinterface* · `{37EA3AD8-EC2E-4A95-825B-BEE753D4178E}`

Generative Design study object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DesignSpace` | `Object` | read/write | Maximum volume that can be used to determine the optimized shape. Takes a body as input. |
| `IsReadyForSolve` | `Boolean` | read-only | Returns true if study has sufficient inputs to Solve. |
| `IsOutOfDate` | `Boolean` | read-only | Returns true if study is out of date. |
| `TargetVolumePercentage` | `Double` | read/write | Specifies the percentage of volume that should remain after solve. Valid values are between 0.05 and 0.95. |
| `Quality` | `UInt` | read/write | Specifies the Quality/Resolution used for solving. Valid values are between 1 and 300. |
| `MinimumRecommendedMaterialOffset` | `Double` | read-only | Returns the minimum recommended material offset for loads, constraints, and preserve regions. |
| `FillVoids` *(hidden)* | `Boolean` | read/write | If true, the optimizer will not be allowed to create fully enclosed voids. |
| `FactorOfSafety` | `Double` | read/write | The factor of safety is the ratio of the maximum allowable stress to the ultimate stress. |
| `OverhangDraftAngleDirection` | [GenerativeOverhangDraftAngleDirectionConstants](enums.md#generativeoverhangdraftangledirectionconstants) | read/write | Prevents creation of overhangs less than the given draft angle in the specified draw direction. |
| `LoadCases` | [GenerativeLoadCases*](GenerativeLoadCases.md) | read-only | Returns the collection of load cases defined for the study. |
| `Loads` | [GenerativeLoads*](GenerativeLoads.md) | read-only | Returns the collection of loads defined for the study. |
| `Constraints` | [GenerativeConstraints*](GenerativeConstraints.md) | read-only | Returns the collection of constraints defined for the study. |
| `PreserveRegions` | [GenerativePreserveRegions*](GenerativePreserveRegions.md) | read-only | Returns the collection of preserve regions defined for the study. |
| `GlobalGravityLoad` | [GenerativeGlobalGravityLoad*](GenerativeGlobalGravityLoad.md) | read-only | Returns the global gravity load object for the study. |
| `OptimizationType` | [GenerativeStudyOptimizationType](enums.md#generativestudyoptimizationtype) | read/write | Specifies the goal for the optimized mass of the resulting mesh body. You can choose to optimize by solving for a specific mass value or to optimize the mass to meet a desired factor of safety. |
| `ActiveLoadCase` | [GenerativeLoadCase*](GenerativeLoadCase.md) | read/write | Returns or sets the active load case for the study. |
| `MaterialSpreadPercentage` *(hidden)* | `Int` | read/write | A value between 0 and 100 that specifies how the material spreads for the optimized body. |
| `GlobalPlanarSymmetry` | [GenerativeGlobalPlanarSymmetry*](GenerativeGlobalPlanarSymmetry.md) | read-only | Returns the global planar symmetry constraint object for the Generative Design study. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Duplicate()` | [GenerativeStudy*](GenerativeStudy.md) | Creates a duplicate copy of the Generative Design study. |
| `Solve([out] Errors As SAFEARRAY(String)*)` | `Object` | Uses the specified study’s inputs and the provided objective to generate an optimized shape.. |
| `IsReadyToSolveDetails([out] ppReasons As SAFEARRAY(GenerativeStudyNotReadyForSolveReasons)*)` | `Boolean` | Returns details about why a study is not ready to be solved. |
| `SetMaterialExtrusion(Axis As GenerativeMaterialExtrusionAxisConstants, Direction As GenerativeMaterialExtrusionDirectionConstants)` | `void` | Sets the material extrusion axis and direction. |
| `GetMaterialExtrusion([out] Axis As GenerativeMaterialExtrusionAxisConstants*, [out] Direction As GenerativeMaterialExtrusionDirectionConstants*)` | `void` | Returns the material extrusion axis and direction. |
