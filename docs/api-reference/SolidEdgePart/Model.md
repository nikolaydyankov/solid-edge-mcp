<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Model

## Model

*dispinterface* · `{49852F7F-A403-11CE-818E-0800363A1E02}`

Represents a collection of features that define a single part.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ExtrudedProtrusions` | [ExtrudedProtrusions*](ExtrudedProtrusions.md) | read-only | Returns the ExtrudedProtrusions collection object for the referenced Model. |
| `BoxFeatures` | [BoxFeatures*](BoxFeatures.md) | read-only | Returns the Boxes collection object for the referenced Model. |
| `CylinderFeatures` | [CylinderFeatures*](CylinderFeatures.md) | read-only | Returns the Cylinders collection object for the referenced Model. |
| `SphereFeatures` | [SphereFeatures*](SphereFeatures.md) | read-only | Returns the Spheres collection object for the referenced Model. |
| `RevolvedProtrusions` | [RevolvedProtrusions*](RevolvedProtrusions.md) | read-only | Returns the RevolvedProtrusions collection object for the referenced Model. |
| `ExtrudedCutouts` | [ExtrudedCutouts*](ExtrudedCutouts.md) | read-only | Returns the ExtrudedCutouts collection object for the referenced Model. |
| `RevolvedCutouts` | [RevolvedCutouts*](RevolvedCutouts.md) | read-only | Returns the RevolvedCutouts collection object for the referenced Model. |
| `Holes` | [Holes*](Holes.md) | read-only | Returns the Holes collection object for the referenced Model. |
| `Ribs` | [Ribs*](Ribs.md) | read-only | Returns the Ribs collection object for the referenced Model. |
| `Thinwalls` | [Thinwalls*](Thinwalls.md) | read-only | Returns the Thinwalls collection object for the referenced Model. |
| `Rounds` | [Rounds*](Rounds.md) | read-only | Returns the Rounds collection object for the referenced Model. |
| `Drafts` | [Drafts*](Drafts.md) | read-only | Returns the Drafts collection object for the referenced Model. |
| `Chamfers` | [Chamfers*](Chamfers.md) | read-only | Returns the Chamfers collection object for the referenced Model. |
| `UserDefinedPatterns` | [UserDefinedPatterns*](UserDefinedPatterns.md) | read-only | Returns the UserDefinedPatterns collection object for the referenced Model. |
| `MirrorCopies` | [MirrorCopies*](MirrorCopies.md) | read-only | Returns the MirrorCopies collection object for the referenced Model. |
| `Tabs` | [Tabs*](Tabs.md) | read-only | Returns the Tabs collection object for the referenced Model. |
| `LoftedProtrusions` | [LoftedProtrusions*](LoftedProtrusions.md) | read-only | Returns the LoftedProtrusions collection object for the referenced Model. |
| `LoftedCutouts` | [LoftedCutouts*](LoftedCutouts.md) | read-only | Returns the LoftedCutouts collection object for the referenced Model. |
| `SweptProtrusions` | [SweptProtrusions*](SweptProtrusions.md) | read-only | Returns the SweptProtrusions collection object for the referenced Model. |
| `SweptCutouts` | [SweptCutouts*](SweptCutouts.md) | read-only | Returns the SweptCutouts collection object for the referenced Model. |
| `Flanges` | [Flanges*](Flanges.md) | read-only | Returns the Flanges collection object for the referenced Model. |
| `BreakCorners` | [BreakCorners*](BreakCorners.md) | read-only | Returns the BreakCorners collection object for the referenced Model. |
| `ContourFlanges` | [ContourFlanges*](ContourFlanges.md) | read-only | Returns the ContourFlanges collection object for the referenced Model. |
| `HelixProtrusions` | [HelixProtrusions*](HelixProtrusions.md) | read-only | Returns the HelixProtrusions collection object for the referenced Model. |
| `HelixCutouts` | [HelixCutouts*](HelixCutouts.md) | read-only | Returns the HelixCutouts collection object for the referenced Model. |
| `Unbends` | [Unbends*](Unbends.md) | read-only | Returns the Unbends collection object for the referenced Model. |
| `Rebends` | [Rebends*](Rebends.md) | read-only | Returns the Rebends collection object for the referenced Model. |
| `Threads` | [Threads*](Threads.md) | read-only | Returns the Threads collection object for the referenced Model. |
| `Louvers` | [Louvers*](Louvers.md) | read-only | Returns the Louvers collection object for the referenced Model. |
| `DrawnCutouts` | [DrawnCutouts*](DrawnCutouts.md) | read-only | Returns the DrawnCutouts collection object for the referenced Model. |
| `Bends` | [Bends*](Bends.md) | read-only | Returns the Bends collection object for the referenced Model. |
| `TubeFeatures` | [TubeFeatures*](TubeFeatures.md) | read-only | Returns the TubeFeatures collection object for the referenced Model object. |
| `WireFeatures` | [WireFeatures*](WireFeatures.md) | read-only | Returns the WireFeatures collection. |
| `RipEdges` | [RipEdges*](RipEdges.md) | read-only | Returns the collection of RipEdge objects. |
| `ConvToSMs` | [ConvToSMs*](ConvToSMs.md) | read-only | Returns the collection of Convert objects. |
| `DelSMFaces` | [DelSMFaces*](DelSMFaces.md) | read-only | Returns the collection of DelSMFace objects. |
| `ChangeBendAngles` | [ChangeBendAngles*](ChangeBendAngles.md) | read-only | Returns the collection of ChangeBendAngle objects. |
| `Hems` | [Hems*](Hems.md) | read-only |  |
| `MatchFlangeFaces` | [MatchFlangeFaces*](MatchFlangeFaces.md) | read-only |  |
| `CrossBrakes` | [CrossBrakes*](CrossBrakes.md) | read-only |  |
| `FeatureGroups` | [FeatureGroups*](FeatureGroups.md) | read-only |  |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Features` | [Features*](Features.md) | read-only | Returns the Features collection object for the referenced Model. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `Body` | `Object` | read-only | Returns the Body object for the referenced object. |
| `HoleGeometries` | [HoleGeometries*](HoleGeometries.md) | read-only | Returns the collection of HoleGeometry objects |
| `IsFacetBody` | `Boolean` | read-only |  |
| `ModelRecomputeEvents` | [ModelRecomputeEvents*](../SolidEdgeFramework/ModelRecomputeEvents.md) | read-only | Returns the ModelRecomputeEvents object for the referenced Model object. |
| `Patterns` | [Patterns*](Patterns.md) | read-only | Returns the Patterns collection object for the referenced Model. |
| `Dimples` | [Dimples*](Dimples.md) | read-only | Returns the Dimples collection object for the referenced Model. |
| `CloseCorners` | [CloseCorners*](CloseCorners.md) | read-only | Returns the CloseCorners collection object for the referenced Model. |
| `Lips` | [Lips*](Lips.md) | read-only | Returns the Lips collection object for the referenced Model. |
| `Jogs` | [Jogs*](Jogs.md) | read-only | Returns the Jogs collection object for the referenced Model. |
| `LoftedFlanges` | [LoftedFlanges*](LoftedFlanges.md) | read-only | Returns the LoftedFlanges collection object for the referenced Model. |
| `Beads` | [Beads*](Beads.md) | read-only | Returns the Beads collection object for the referenced Model object. |
| `Thickens` | [Thickens*](Thickens.md) | read-only | Returns the Thickens collection object for the referenced Model object. |
| `Thins` | [Thins*](Thins.md) | read-only | Returns the Thins collection object for the referenced Model object. |
| `ReplaceFaces` | [ReplaceFaces*](ReplaceFaces.md) | read-only | Returns the ReplaceFaces collection object for the referenced Model. |
| `WebNetworks` | [WebNetworks*](WebNetworks.md) | read-only | Returns the WebNetworks collection object for the referenced Model. |
| `BooleanFeatures` | [BooleanFeatures*](BooleanFeatures.md) | read-only | Returns the BooleanFeatures object for the referenced Model object. |
| `NormalCutouts` | [NormalCutouts*](NormalCutouts.md) | read-only | Returns the NormalCutouts object for the referenced Model. |
| `NormalToFaceProtrusions` | [NormalToFaceProtrusions*](NormalToFaceProtrusions.md) | read-only | Returns the NormalToFaceProtrusions object for the referenced Model. |
| `NormalToFaceCutouts` | [NormalToFaceCutouts*](NormalToFaceCutouts.md) | read-only | Returns the NormalToFaceCutouts object for the referenced Model. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `DeleteFaces` | [DeleteFaces*](DeleteFaces.md) | read-only | Represents a collection of delete face objects. |
| `CopiedParts` | [CopiedParts*](CopiedParts.md) | read-only | Represents a collection of copied part objects. |
| `MirrorParts` | [MirrorParts*](MirrorParts.md) | read-only | Returns the MirrorParts object for the referenced Model. |
| `PartingSplits` | [PartingSplits*](PartingSplits.md) | read-only | Returns the PartingSplits collection. |
| `SplitFaces` | [SplitFaces*](SplitFaces.md) | read-only | Returns the SplitFaces collection. |
| `PatternParts` | [PatternParts*](PatternParts.md) | read-only | Returns the PatternParts collection. |
| `Vents` | [Vents*](Vents.md) | read-only | Returns the Vents collection. |
| `MountingBossCollection` | [MountingBossCollection*](MountingBossCollection.md) | read-only | Returns the MountingBossCollection collection. |
| `ResizeHoles` | [ResizeHoles*](ResizeHoles.md) | read-only | Returns the ResizeHoles collection. |
| `ResizeRounds` | [ResizeRounds*](ResizeRounds.md) | read-only | Returns the ResizeRounds collection. |
| `ResizeBends` | [ResizeBends*](ResizeBends.md) | read-only | Returns the ResizeBends collection. |
| `FaceMoves` | [FaceMoves*](FaceMoves.md) | read-only |  |
| `FaceRotates` | [FaceRotates*](FaceRotates.md) | read-only |  |
| `FaceOffsets` | [FaceOffsets*](FaceOffsets.md) | read-only |  |
| `DeleteHoles` | [DeleteHoles*](DeleteHoles.md) | read-only | Represents a collection of delete hole objects. |
| `DeleteRegions` | [DeleteRegions*](DeleteRegions.md) | read-only | Represents a collection of Delete Region features |
| `DeleteBlends` | [DeleteBlends*](DeleteBlends.md) | read-only | Represents a collection of delete blend objects. |
| `Gussets` | [Gussets*](Gussets.md) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `IsModelActive` | `Boolean` | read-only |  |
| `DisplayCenterOfMass` | `Boolean` | read/write |  |
| `DisplayCenterOfVolume` | `Boolean` | read/write |  |
| `DisplayPrincipalAxes` | `Boolean` | read/write |  |
| `Blends` | [Blends*](Blends.md) | read-only |  |
| `LiveSections` | [LiveSections*](LiveSections.md) | read-only |  |
| `Etches` | [Etches*](Etches.md) | read-only | Returns the Etches collection object for the referenced Model. |
| `OffsetEdges` | [OffsetEdges*](OffsetEdges.md) | read-only | Returns the OffsetEdges collection. |
| `Slots` | [Slots*](Slots.md) | read-only |  |
| `Unions` | [Unions*](Unions.md) | read-only |  |
| `Subtracts` | [Subtracts*](Subtracts.md) | read-only |  |
| `Intersects` | [Intersects*](Intersects.md) | read-only |  |
| `Splits` | [Splits*](Splits.md) | read-only |  |
| `BodyName` | `String` | read/write |  |
| `IsBodyActive` | `Boolean` | read-only |  |
| `IsBodyAssemblyActive` | `Boolean` | read-only |  |
| `BodyType` | [AddBodyTypeConstants](enums.md#addbodytypeconstants) | read-only |  |
| `MultiBodyPublishStatus` | [MultiBodyPublishStatusConstants](enums.md#multibodypublishstatusconstants) | read-only |  |
| `MultiBodyPublishFileName` | `String` | read/write |  |
| `RedefineFaces` | [RedefineFaces*](RedefineFaces.md) | read-only |  |
| `EmbossFeatures` | [EmbossFeatures*](EmbossFeatures.md) | read-only |  |
| `Enclosures` | [Enclosures*](Enclosures.md) | read-only | Returns the Enclosures collection |
| `ConvertPartToSMCollection` | [ConvertPartToSMCollection*](ConvertPartToSMCollection.md) | read-only |  |
| `PartFilletWelds` | [PartFilletWelds*](PartFilletWelds.md) | read-only |  |
| `PartGrooveWelds` | [PartGrooveWelds*](PartGrooveWelds.md) | read-only |  |
| `PartStitchWelds` | [PartStitchWelds*](PartStitchWelds.md) | read-only |  |
| `PartLabelWelds` | [PartLabelWelds*](PartLabelWelds.md) | read-only |  |
| `BlankSurfaces` | [BlankSurfaces*](BlankSurfaces.md) | read-only | Returns the BlankSurfaces collection |
| `ScaleBodyFeatures` | [ScaleBodyFeatures*](ScaleBodyFeatures.md) | read-only | Returns Scale Body Features collection |
| `SolidSweptCutouts` | [SolidSweptCutouts*](SolidSweptCutouts.md) | read-only | Returns Solid Swept Cutout Features collection |
| `SolidSweptProtrusions` | [SolidSweptProtrusions*](SolidSweptProtrusions.md) | read-only | Returns Solid Swept Protrusion Features collection |
| `IsBodyReplaceable` | `Boolean` | read-only | Returns VARIANT_TRUE if body is replaceable |
| `SlotGroups` | [SlotGroups*](SlotGroups.md) | read-only | Returns the SlotGroup collection. |
| `AutoSimplifyFeatures` | [AutoSimplifyFeatures*](AutoSimplifyFeatures.md) | read-only | Returns the Auto-Simplify collection |
| `IsBodyOptimized` | `Boolean` | read-only | Returns True if body is optimized |
| `BendBulgeReliefFeatures` | [BendBulgeReliefFeatures*](BendBulgeReliefFeatures.md) | read-only | Returns the Bulge Relief Feature Collection |
| `MultiEdgeFlanges` | [MultiEdgeFlanges*](MultiEdgeFlanges.md) | read-only | Returns Multi Edge Flange Feature Collection |
| `IsMixedFacetBody` | `Boolean` | read-only | Returns true if body is mixed facet geometry |
| `GussetPlates` | [AsmGussetPlateCollection*](AsmGussetPlateCollection.md) | read-only | Radiates cylindrical ,spherical ,conical and toroidal geometry |
| `TrimExtendCollection` | [AsmTrimExtendCollection*](AsmTrimExtendCollection.md) | read-only | Return TrimExtend Collection |
| `AssemblyTrimTubes` | [AssemblyTrimTubeFeatures*](AssemblyTrimTubeFeatures.md) | read-only | Returns the Assembly Trim Tube Features Collection |
| `TabAndSlotFeatures` | [TabAndSlotFeatures*](TabAndSlotFeatures.md) | read-only | Returns TabAndSlotFeature Collection |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `ComputePhysicalProperties(Density As Double, Accuracy As Double, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*, [out] Status As Int*)` | `void` | Calculates the physical properties of the referenced object. |
| `GetPhysicalProperties([out] Status As Int*, [out] Density As Double*, [out] Accuracy As Double*, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*)` | `void` | Returns the current physical properties of the referenced object. |
| `ComputePhysicalPropertiesRelativeToCoordinateSystem(Density As Double, Accuracy As Double, InCoordinateSystem As Object, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*, [out] Status As Int*)` | `void` | Computes Physical Properties relative to the given coordinate system. |
| `GetPhysicalPropertiesRelativeToCoordinateSystem(InCoordinateSystem As Object, [out] Status As Int*, [out] Density As Double*, [out] Accuracy As Double*, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*)` | `void` | Gets Physical Properties relative to the given coordinate system. |
| `RollToFeature(Feature As Object, DisplayPart As Boolean)` | `void` | Rolls the referenced Model object back to a specified feature. |
| `Recompute([Feature As Variant])` | `void` | Recalculates the relationships among Features in the referenced Model object. |
| `SaveBody(FileName As String, [NewDocumentType As Variant], [ParasolidVersion As Variant])` | `void` | Saves the body of this model to the specified document in the specified format |
| `ComputePhysicalPropertiesWithSpecifiedDensity(Density As Double, Accuracy As Double, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*, [out] Status As Int*)` | `void` |  |
| `MakeActive()` | `void` |  |
| `Attach(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, bAdd As Boolean, fpcSide As FeaturePropertyConstants)` | `void` |  |
| `Detach(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*)` | `IUnknown` |  |
| `ReorderBlends(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*)` | `IUnknown` |  |
| `ActivateBody()` | `void` |  |
| `ActivateAssemblyBody()` | `void` |  |
| `HealAndOptimizeBody(bHeal As Boolean, bOptimize As Boolean)` | `void` |  |
| `GetFaultsOfBody([out] NumPrimaryFaultGeometries As Long*, [out] PrimaryFaultGeometries As SAFEARRAY(Object)*, [out] NumSecondaryFaultGeometries As Long*, [out] SecondaryFaultGeometries As SAFEARRAY(Object)*, [out] FaultStates As SAFEARRAY(Long)*, [out] Positions As SAFEARRAY(Double)*)` | `void` |  |
| `GetSmallFacesOfBody(dFitInRadius As Double, [out] NumSmallFaces As Long*, [out] SmallFaces As SAFEARRAY(Object)*, [out] SizeOfSmallFaces As SAFEARRAY(Double)*)` | `void` |  |
| `GetSpikeFacesOfBody(dSpikeWidth As Double, [out] NumSpikeFaces As Long*, [out] SpikeFaces As SAFEARRAY(Object)*, [out] WidthOfSpikeFaces As SAFEARRAY(Double)*)` | `void` |  |
| `GetSliverFacesOfBody(dSliverTolerance As Double, [out] NumSliverFaces As Long*, [out] SliverFaces As SAFEARRAY(Object)*, [out] WidthOfSliverFaces As SAFEARRAY(Double)*)` | `void` |  |
| `GetFacesByAreaOfBody(dAreaLessThan As Double, [out] NumFaces As Long*, [out] ByAreaFaces As SAFEARRAY(Object)*, [out] SurfaceAreaOfFaces As SAFEARRAY(Double)*)` | `void` |  |
| `GetShorterEdgesOfBody(dEdgeShorterThan As Double, [out] NumShorterEdges As Long*, [out] ShorterEdges As SAFEARRAY(Object)*, [out] EdgeLengthOfEdges As SAFEARRAY(Double)*)` | `void` |  |
| `SyncLinearMove(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, MoveConnectedFaceType As MoveConnectedFaceTypes, MovePrecedenceType As MovePrecedenceConstants, StartKeyPtObj As Object, StartPtX As Double, StartPtY As Double, StartPtZ As Double, DirectionX As Double, DirectionY As Double, DirectionZ As Double, ExtentKeyPtObj As Object, ExtentDistance As Double, bCopy As Boolean, bDetach As Boolean)` | `void` | Linear move of synchronous faces |
| `SyncPlanarMove(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, MoveConnectedFaceType As MoveConnectedFaceTypes, MovePrecedenceType As MovePrecedenceConstants, PlaneNormalX As Double, PlaneNormalY As Double, PlaneNormalZ As Double, StartKeyPtObj As Object, StartPtX As Double, StartPtY As Double, StartPtZ As Double, DirectionX As Double, DirectionY As Double, DirectionZ As Double, ExtentKeyPtObj As Object, ExtentDistance As Double, bCopy As Boolean, bDetach As Boolean)` | `void` | Planar move of synchronous faces |
| `SyncRotate(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, MoveConnectedFaceType As MoveConnectedFaceTypes, MovePrecedenceType As MovePrecedenceConstants, AxisStartKeyPtObj As Object, AxisStartPtX As Double, AxisStartPtY As Double, AxisStartPtZ As Double, AxisEndKeyPtObj As Object, AxisEndPtX As Double, AxisEndPtY As Double, AxisEndPtZ As Double, RotationAngle As Double, bCopy As Boolean, bDetach As Boolean)` | `void` | Rotate synchronous faces |
| `BindKeyToTopology([in,out] ReferenceKey As SAFEARRAY(Byte)*, [out] Object As Object*)` | `void` | Binds a specified reference key to a specified TopologyReference object. |
| `ReplaceBody(FileName As String)` | `void` | Replace Feature Body in SolidEdge with FileName as Input |
| `ReplaceBodyByTag(BodyTag As Int)` | `void` | Replace Feature Body in SolidEdge with Tag as Input |
| `HealAndOptimizeBodyEx(bHeal As Boolean, bOptimize As Boolean, bClean As Boolean, bFullBodyOptimize As Boolean, bReport As Boolean, FileName As String)` | `void` | Heal And Optimize Body |
| `HealAndOptimizeWithMeshOptions(bHeal As Boolean, bOptimize As Boolean, bClean As Boolean, bFullBodyOptimize As Boolean, bReport As Boolean, FileName As String, bDeleteFacets As Boolean, bFillHoles As Boolean, eFillHoleTypes As FillHoleType)` | `void` | Heal and optimize with delete and fill mesh option |
| `GetSubdivisionLiftSegmentCount(eDragType As SubdivisionDragTypeConstants)` | `Int` | Gets Subdivision Lift Segment Count |
| `SetSubdivisionLiftSegmentCount(eDragType As SubdivisionDragTypeConstants, nSegmentCount As Int)` | `void` | Sets Subdivision Lift Segment Count |
| `SyncRadiate(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, RadiateValue As Double, bRadiateAllCoAxialFaces As Boolean, [nNumberOfMovingGroups As Int*], [MovingGroupPositions As SAFEARRAY(Double)*], [NumberOfEntitiesInEachMovingGroup As SAFEARRAY(Long)*], [MovingGroupEntities As SAFEARRAY(Object)*])` | `void` | Radiates cylindrical ,spherical ,conical and toroidal geometry |
| `SaveEachModelFaceAsOBJ(FileName As String)` | `void` |  |
