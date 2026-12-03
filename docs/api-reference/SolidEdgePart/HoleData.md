<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / HoleData

## HoleData

*dispinterface* · `{0FD1A8BF-E221-11CE-81B1-0800363A1E02}`

Contains the characteristics of an associated Hole object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `HoleType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the type of hole. |
| `CounterboreDiameter` | `Double` | read/write | Sets and returns the diameter of the counterbore for an associated Hole object. |
| `CounterboreDepth` | `Double` | read/write | Sets and returns the depth of the counterbore for an associated Hole object. |
| `CountersinkDiameter` | `Double` | read/write | Sets and returns the diameter of the countersink for an associated Hole object. |
| `CountersinkAngle` | `Double` | read/write | Sets and returns the angle of the countersink for an associated Hole object. |
| `BottomAngle` | `Double` | read/write | Sets and returns the angle of the bottom of a finite hole. |
| `TreatmentType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the type of treatment for the referenced object. |
| `TaperMethod` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the taper definition through the referenced HoleData object. |
| `Taper` | `Double` | read/write | Sets and returns the taper type. |
| `ThreadDepthMethod` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the method in which a thread is defined. |
| `ThreadDepth` | `Double` | read/write | Sets and returns the depth of a thread. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `HoleDiameter` | `Double` | read/write | Sets and returns the diameter of an associated Hole object. |
| `ThreadMinorDiameter` | `Double` | read/write | Sets and returns the minor diameter of the thread for an associated Hole object. |
| `ThreadDescription` | `String` | read/write | Sets and returns the description of the thread. |
| `VBottomDimType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Specifies where dimensions are calculated for the referenced HoleData object when the TaperMethod is set to igVShaped. |
| `TaperDimType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Specifies whether the Taper dimension is to be specified from the top or the bottom for the referenced HoleData object. |
| `CounterboreProfileLocationType` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets or returns the location of the counterbore profile for an associated Hole object by way of the referenced HoleData object. |
| `TaperLValue` | `Double` | read/write | Specifies the value to be applied to the hole Length for the referenced HoleData object. |
| `TaperRValue` | `Double` | read/write | Specifies the value to be applied to the hole Radius for the referenced HoleData object. |
| `InternalThreadDescription` | `String` | read/write | Sets and returns the description associated with the internal diameter of the tapered thread. |
| `ThreadSetting` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write | Sets and returns the thread setting type. |
| `OutsideEffectiveThreadLength` | `Double` | read/write | Sets and returns the effective thread length associated with the outer diameter. |
| `InsideEffectiveThreadLength` | `Double` | read/write | Sets and returns the effective thread length associated with the inner diameter. |
| `ThreadHeight` | `Double` | read/write | Sets and returns the thread height. |
| `ThreadTaperAngle` | `Double` | read/write | Sets and returns the taper for the threads. |
| `ThreadNominalDiameter` | `Double` | read/write | Sets and returns the nominal diameter of the thread for an associated Hole object. |
| `ThreadExternalDiameter` | `Double` | read/write | Sets and returns the external diameter of the thread for an associated Hole object. |
| `ThreadDataByDescription` | `String` | write-only | Sets and returns thread data by description. |
| `IsThreadLeftHanded` | `Long` | read/write | Sets and returns the thread direction. |
| `Units` | [HoleDataUnitsConstants](enums.md#holedataunitsconstants) | read/write | Sets and returns the units in which the line width is defined. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Standard` | `String` | read/write | Sets and returns the database used for standardized Hole data. |
| `SubType` | `String` | read/write | Sets and returns the Hole subtype. |
| `Size` | `String` | read/write | Sets and returns the Hole size. |
| `Fit` | `String` | read/write | Sets and returns the Hole fit. |
| `ThreadDiameterOption` | [ThreadDiameterOptionConstants](enums.md#threaddiameteroptionconstants) | read/write | Sets and returns the Thread diameter option. |
| `ThreadTapDrillDiameter` | `Double` | read/write | Sets and returns the Tap Drill diameter. |
| `HeadClearance` | `Double` | read/write | Sets and returns the head clearance |
| `ThreadLocation` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read-only | Gets the thread location that is whether it is Outside or Inside. |
| `ThreadOffset` | `Double` | read/write | Sets and returns the Thread Offset. |
| `IsHoleDiameterToleranceApplied` | `Long` | read/write | Sets and returns the Is Hole Diameter Tolerance Applied. |
| `HoleDiameterToleranceType` | [HoleToleranceTypeConstants](enums.md#holetolerancetypeconstants) | read/write | Sets and returns the Hole Diameter Tolerance Type. |
| `HoleDiameterUnitToleranceUpper` | `Double` | read/write | Gets the Hole Diameter Unit Tolerance Upper |
| `HoleDiameterUnitToleranceLower` | `Double` | read/write | Gets the Hole Diameter Unit Tolerance Lower |
| `HoleDiameterToleranceHoleClassUpper` | `Double` | read-only | Gets the Hole Diameter Tolerance Data Hole Class Upper |
| `HoleDiameterToleranceHoleClassLower` | `Double` | read-only | Gets the Hole Diameter Tolerance Data Hole Class Lower |
| `HoleDiameterToleranceHoleClassName` | `String` | read/write | Gets the Hole Diameter Tolerance Data Hole Class Name |
| `HoleDiameterToleranceShaftClassName` | `String` | read/write | Gets the Hole Diameter Tolerance Data Shaft Class Name |
| `IsCounterBoreDiameterToleranceApplied` | `Long` | read/write | Sets and returns the Is Counter Bore Diameter Tolerance Applied. |
| `CounterBoreDiameterToleranceType` | [HoleToleranceTypeConstants](enums.md#holetolerancetypeconstants) | read/write | Sets and returns the Counter Bore Diameter Tolerance Type. |
| `CounterBoreDiameterUnitToleranceUpper` | `Double` | read/write | Gets the Counter Bore Diameter Unit Tolerance Upper |
| `CounterBoreDiameterUnitToleranceLower` | `Double` | read/write | Gets the Counter Bore Diameter Unit Tolerance Lower |
| `CounterBoreDiameterToleranceHoleClassUpper` | `Double` | read-only | Gets the Counter Bore Diameter Tolerance Data Hole Class Upper |
| `CounterBoreDiameterToleranceHoleClassLower` | `Double` | read-only | Gets the Counter Bore Diameter Tolerance Data Hole Class Lower |
| `CounterBoreDiameterToleranceHoleClassName` | `String` | read/write | Gets the Counter Bore Diameter Tolerance Data Hole Class Name |
| `CounterBoreDiameterToleranceShaftClassName` | `String` | read/write | Gets the Counter Bore Diameter Tolerance Data Shaft Class Name |
| `IsCounterBoreDepthToleranceApplied` | `Long` | read/write | Sets and returns the Is Counter Bore Depth Tolerance Applied. |
| `CounterBoreDepthToleranceType` | [HoleToleranceTypeConstants](enums.md#holetolerancetypeconstants) | read/write | Sets and returns the Counter Bore Depth Tolerance Type. |
| `CounterBoreDepthUnitToleranceUpper` | `Double` | read/write | Gets the Counter Bore Depth Unit Tolerance Upper |
| `CounterBoreDepthUnitToleranceLower` | `Double` | read/write | Gets the Counter Bore Depth Unit Tolerance Lower |
| `CounterBoreDepthToleranceHoleClassUpper` | `Double` | read-only | Gets the Counter Bore Depth Tolerance Data Hole Class Upper |
| `CounterBoreDepthToleranceHoleClassLower` | `Double` | read-only | Gets the Counter Bore Depth Tolerance Data Hole Class Lower |
| `CounterBoreDepthToleranceHoleClassName` | `String` | read/write | Gets the Counter Bore Depth Tolerance Data Hole Class Name |
| `CounterBoreDepthToleranceShaftClassName` | `String` | read/write | Gets the Counter Bore Depth Tolerance Data Shaft Class Name |
| `IsCounterSinkDiameterToleranceApplied` | `Long` | read/write | Sets and returns the Is Counter Sink Diameter Tolerance Applied. |
| `CounterSinkDiameterToleranceType` | [HoleToleranceTypeConstants](enums.md#holetolerancetypeconstants) | read/write | Sets and returns the Counter Sink Diameter Tolerance Type. |
| `CounterSinkDiameterUnitToleranceUpper` | `Double` | read/write | Gets the Counter Sink Diameter Unit Tolerance Upper |
| `CounterSinkDiameterUnitToleranceLower` | `Double` | read/write | Gets the Counter Sink Diameter Unit Tolerance Lower |
| `CounterSinkDiameterToleranceHoleClassUpper` | `Double` | read-only | Gets the Counter Sink Diameter Tolerance Data Hole Class Upper |
| `CounterSinkDiameterToleranceHoleClassLower` | `Double` | read-only | Gets the Counter Sink Diameter Tolerance Data Hole Class Lower |
| `CounterSinkDiameterToleranceHoleClassName` | `String` | read/write | Gets the Counter Sink Diameter Tolerance Data Hole Class Name |
| `CounterSinkDiameterToleranceShaftClassName` | `String` | read/write | Gets the Counter Sink Diameter Tolerance Data Shaft Class Name |
| `IsHoleDepthToleranceApplied` | `Long` | read/write | Sets and returns the Is Hole Depth Tolerance Applied. |
| `HoleDepthToleranceType` | [HoleToleranceTypeConstants](enums.md#holetolerancetypeconstants) | read/write | Sets and returns the Hole Depth Tolerance Type. |
| `HoleDepthUnitToleranceUpper` | `Double` | read/write | Gets the Hole Depth Unit Tolerance Upper |
| `HoleDepthUnitToleranceLower` | `Double` | read/write | Gets the Hole Depth Unit Tolerance Lower |
| `HoleDepthToleranceHoleClassUpper` | `Double` | read-only | Gets the Hole Depth Tolerance Data Hole Class Upper |
| `HoleDepthToleranceHoleClassLower` | `Double` | read-only | Gets the Hole Depth Tolerance Data Hole Class Lower |
| `HoleDepthToleranceHoleClassName` | `String` | read/write | Gets the Hole Depth Tolerance Data Hole Class Name |
| `HoleDepthToleranceShaftClassName` | `String` | read/write | Gets the Hole Depth Tolerance Data Shaft Class Name |
| `IsHeadClearanceToleranceApplied` | `Long` | read/write | Sets and returns the Is Head Clearance Tolerance Applied. |
| `HeadClearanceToleranceType` | [HoleToleranceTypeConstants](enums.md#holetolerancetypeconstants) | read/write | Sets and returns the Head Clearance Tolerance Type. |
| `HeadClearanceUnitToleranceUpper` | `Double` | read/write | Gets the Head Clearance Unit Tolerance Upper |
| `HeadClearanceUnitToleranceLower` | `Double` | read/write | Gets the Head Clearance Unit Tolerance Lower |
| `HeadClearanceToleranceHoleClassUpper` | `Double` | read-only | Gets the Head Clearance Tolerance Data Hole Class Upper |
| `HeadClearanceToleranceHoleClassLower` | `Double` | read-only | Gets the Head Clearance Tolerance Data Hole Class Lower |
| `HeadClearanceToleranceHoleClassName` | `String` | read/write | Gets the Head Clearance Tolerance Data Hole Class Name |
| `HeadClearanceToleranceShaftClassName` | `String` | read/write | Gets the Head Clearance Tolerance Data Shaft Class Name |
| `IsThreadTaperDepthToleranceApplied` | `Long` | read/write | Sets and returns the Is Thread Taper Depth Tolerance Applied. |
| `ThreadTaperDepthToleranceType` | [HoleToleranceTypeConstants](enums.md#holetolerancetypeconstants) | read/write | Sets and returns the Thread Taper Depth Tolerance Type. |
| `ThreadTaperDepthUnitToleranceUpper` | `Double` | read/write | Gets the Thread Taper Depth Unit Tolerance Upper |
| `ThreadTaperDepthUnitToleranceLower` | `Double` | read/write | Gets the Thread Taper Depth Unit Tolerance Lower |
| `ThreadTaperDepthToleranceHoleClassUpper` | `Double` | read-only | Gets the Thread Taper Depth Tolerance Data Hole Class Upper |
| `ThreadTaperDepthToleranceHoleClassLower` | `Double` | read-only | Gets the Thread Taper Depth Tolerance Data Hole Class Lower |
| `ThreadTaperDepthToleranceHoleClassName` | `String` | read/write | Gets the Thread Taper Depth Tolerance Data Hole Class Name |
| `ThreadTaperDepthToleranceShaftClassName` | `String` | read/write | Gets the Thread Taper Depth Tolerance Data Shaft Class Name |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Transfer()` | `void` |  |
| `SetStartChamfer(ChamferOn As Long, Setback As Double, Angle As Double)` | `void` | Sets the parameters for Start Chamfer |
| `GetStartChamfer([out] ChamferOn As Long*, [out] Setback As Double*, [out] Angle As Double*)` | `void` | Gets the parameters for Start Chamfer |
| `SetNeckChamfer(ChamferOn As Long, Setback As Double, Angle As Double)` | `void` | Sets the parameters for Neck Chamfer |
| `GetNeckChamfer([out] ChamferOn As Long*, [out] Setback As Double*, [out] Angle As Double*)` | `void` | Gets the parameters for Neck Chamfer |
| `SetEndChamfer(ChamferOn As Long, Setback As Double, Angle As Double)` | `void` | Sets the parameters for End Chamfer |
| `GetEndChamfer([out] ChamferOn As Long*, [out] Setback As Double*, [out] Angle As Double*)` | `void` | Gets the parameters for End Chamfer |
| `GetPhysicalThreadClearance([out] ePhysicalThreadClearanceType As PhysicalThreadClearanceTypeConstants*, [out] dClearance As Double*)` | `void` | Gets the Physical Thread Clearance Type and Value. |
| `SetPhysicalThreadClearance(ePhysicalThreadClearanceType As PhysicalThreadClearanceTypeConstants, dClearance As Double)` | `void` | Sets the Physical Thread Clearance Type and Value. |
