<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldmentModel

## WeldmentModel

*dispinterface* · `{40AA08B7-1A34-11D4-A41E-0004AC96A939}`

Represents a collection of features that define a single weldment.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Features` | [Features*](Features.md) | read-only | Returns the Features collection object for the referenced WeldmentModel. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `WeldExtrudedCutouts` | [WeldExtrudedCutouts*](WeldExtrudedCutouts.md) | read-only | Returns the WeldExtrudedCutouts collection object. |
| `WeldBeadByExtrudedProtrusions` | [WeldBeadByExtrudedProtrusions*](WeldBeadByExtrudedProtrusions.md) | read-only | Returns the WeldBeadByExtrudedProtrusions collection object. |
| `WeldBeadBySweptProtrusions` | [WeldBeadBySweptProtrusions*](WeldBeadBySweptProtrusions.md) | read-only | Returns the WeldBeadBySweptProtrusions collection object. |
| `WeldBeadByRevolvedProtrusions` | [WeldBeadByRevolvedProtrusions*](WeldBeadByRevolvedProtrusions.md) | read-only | Returns the WeldBeadByRevolvedProtrusions collection object. |
| `WeldRounds` | [WeldRounds*](WeldRounds.md) | read-only | Returns the WeldRounds collection object. |
| `WeldChamfers` | [WeldChamfers*](WeldChamfers.md) | read-only | Returns the WeldChamfers collection object. |
| `WeldHoles` | [WeldHoles*](WeldHoles.md) | read-only | Returns the WeldHoles collection object. |
| `WeldRevolvedCutouts` | [WeldRevolvedCutouts*](WeldRevolvedCutouts.md) | read-only | Returns the WeldRevolvedCutouts collection object. |
| `LabelWelds` | [LabelWelds*](LabelWelds.md) | read-only | Returns the LabelWelds collection object. |
| `PartModels` | [WeldPartModels*](WeldPartModels.md) | read-only | Returns the associated PartModels object for the referenced WeldmentModel object. |
| `BeadModels` | [WeldBeadModels*](WeldBeadModels.md) | read-only | Returns the associated BeadModels object for the referenced WeldmentModel object. |
| `FilletWelds` | [FilletWelds*](FilletWelds.md) | read-only | Returns the FilletWelds collection object. |
| `GrooveWelds` | [GrooveWelds*](GrooveWelds.md) | read-only | Returns the GrooveWelds collection object. |
| `WeldPatterns` | [WeldPatterns*](WeldPatterns.md) | read-only | Returns the WeldPatterns collection object. |
| `WeldMirrors` | [WeldMirrors*](WeldMirrors.md) | read-only | Returns the WeldMirrors collection object. |
| `FileName` | `String` | read-only | Returns the file name of the referenced document. |
| `AssemblyWeldments` | [AssemblyWeldments*](AssemblyWeldments.md) | read-only | Returns the AssemblyWeldments collection. |
| `StitchWelds` | [StitchWelds*](StitchWelds.md) | read-only | Returns the StitchWelds collection object. |
| `DisplayCenterOfMass` | `Boolean` | read/write |  |
| `DisplayCenterOfVolume` | `Boolean` | read/write |  |
| `DisplayPrincipalAxes` | `Boolean` | read/write |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `RollToFeature(Feature As Object, DisplayPart As Boolean)` | `void` | Rolls the referenced Model object back to a specified feature. |
| `RollToSection(SectionTypeToRollTo As WeldmentSectionTypeConstants)` | `void` | Rolls the referenced WeldmentModel object back to a specified section. |
| `ComputePhysicalProperties(Density As Double, Accuracy As Double, BeadDensity As Double, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*, [out] Status As Int*)` | `void` | Calculates the physical properties of the referenced object. |
| `GetPhysicalProperties([out] Status As Int*, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*)` | `void` | Returns the current physical properties of the referenced object. |
| `ComputePhysicalPropertiesRelativeToCoordinateSystem(Density As Double, Accuracy As Double, BeadDensity As Double, CoordinateSystem As Object, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*, [out] Status As Int*)` | `void` | Computes Physical Properties relative to the given coordinate system. |
| `GetPhysicalPropertiesRelativeToCoordinateSystem(CoordinateSystem As Object, [out] Status As Int*, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*)` | `void` | Gets Physical Properties relative to the given coordinate system. |
