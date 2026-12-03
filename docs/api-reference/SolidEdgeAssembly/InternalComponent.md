<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / InternalComponent

## InternalComponent

*dispinterface* · `{7C4A9134-D124-4EEE-A233-AAE354844A24}`

Allows manipulation of Internal component objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Count` | `Long` | read-only | Returns the count of bodies in the Internal component object. |
| `Models` | [Models*](../SolidEdgePart/Models.md) | read-only | Returns the Models collection object for the referenced document object. |
| `Constructions` | [Constructions*](../SolidEdgePart/Constructions.md) | read-only | Returns the Constructions collection object. |
| `ModelingMode` | [ModelingModeConstants](../SolidEdgePart/enums.md#modelingmodeconstants) | read/write | Gets or sets Modeling Mode to Syncronous or Ordered |
| `Sketches` | [Sketchs*](../SolidEdgePart/Sketchs.md) | read-only | Returns the Sketches collection object for the referenced document object. |
| `ProfileSets` | [ProfileSets*](../SolidEdgePart/ProfileSets.md) | read-only | Returns the ProfileSets collection object for the referenced document object. |
| `PartRefPlanes` | [RefPlanes*](../SolidEdgePart/RefPlanes.md) | read-only | Returns the RefPlanes collection object for the referenced document object. |
| `RefAxes` | [RefAxes*](../SolidEdgePart/RefAxes.md) | read-only | Returns the RefAxes collection object for the referenced document object. |
| `BendTable` | [BendTable*](../SolidEdgePart/BendTable.md) | read-only |  |
| `UsedSketches` | [UsedSketches*](../SolidEdgePart/UsedSketches.md) | read-only | Represents a collection of UsedSketches in PartDocument. |
| `UserDefinedSets` | [UserDefinedSets*](../SolidEdgePart/UserDefinedSets.md) | read-only |  |
| `Constraints` | [Constraints*](../SolidEdgePart/Constraints.md) | read-only |  |
| `DisableMoveToSynchronous` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetType()` | [InternalComponentTypeConstant](enums.md#internalcomponenttypeconstant) | Returns the type constant of a Internal component object. |
| `Optimize()` | `void` | Optimizes bodies of a Internal component object. |
| `DeleteBodies()` | `void` | Deletes all the bodies in the Internal component object. |
| `GetBodies([out] NumberOfBodies As Long*, [out] Bodies As SAFEARRAY(Object)*)` | `void` | Get the bodies in the Internal component object. |
| `EditStart()` | `void` | Enter in to Modeling In Assembly environment. |
| `EditEnd()` | `void` | Exit from Modeling In Assembly environment. |
| `MoveBody(BodyProxy As Object)` | `void` | Move body to this Internal Component. |
| `MakeActive()` | `void` | Sets this as active Internal Component for feature addition. |
| `IsActive()` | `Boolean` | Returns true if this is active Internal Component. |
| `GetSheetMetalParameter(Parameter As SheetMetalGlobalConstants, [out] Value As Variant*)` | `void` | Gets the value of a specified Sheet Metal parameter for the referenced Internal Component. |
| `SetSheetMetalParameter(Parameter As SheetMetalGlobalConstants, Value As Variant)` | `void` | Sets the value of a specified Sheet Metal parameter for the referenced Internal Component. |
| `Separate(NumberOfFeatures As Long, Features As SAFEARRAY(Object)*)` | `void` |  |
| `Break(NumberOfFeatures As Long, [in,out] Features As SAFEARRAY(Object)*)` | `void` |  |
| `MoveToSynchronous(pFeatureUnk As Object, bIgnoreWarnings As Boolean, bExtendSelection As Boolean, [out] NumberOfFeaturesCausingError As Long*, [out] ErrorMessageArray As SAFEARRAY(String)*, [out] NumberOfFeaturesCausingWarning As Long*, [out] WarningMessageArray As SAFEARRAY(String)*, [out] VolumeDifference As Double*)` | `void` |  |
| `TransformToSynchronousSheetmetal(pRefFace As Object, [nEdgeNum As Long], [EdgesArray As SAFEARRAY(Object)*], [BRType As Variant], [dBRWidth As Double], [dBRLength As Double], [dBendRadius As Double], [dNeutralFactor As Double])` | `void` |  |
| `GetCurrentMaterialName([out] bstrMaterialName As String*)` | `void` |  |
| `GetCurrentGageName([out] bstrGageName As String*)` | `void` |  |
| `GetOODStatusofMaterialAndGage([out] vbMaterialPropOOD As Boolean*, [out] vbGagePropOOD As Boolean*)` | `void` |  |
| `GetPhysicalProperties([out] Status As Int*, [out] Density As Double*, [out] Accuracy As Double*, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*)` | `void` |  |
| `TransformToSyncSheetmetalByBendDeductionOrBendAllowance(pRefFace As Object, [nEdgeNum As Long], [EdgesArray As SAFEARRAY(Object)*], [BRType As Variant], [dBRWidth As Double], [dBRLength As Double], [dBendRadius As Double], [dNeutralFactor As Double], [vtBendCalculationMethod As Variant], [vtBendCalculationMethodValue As Variant])` | `void` |  |
