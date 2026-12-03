<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ConstructionModel

## ConstructionModel

*dispinterface* · `{20C65610-AF87-11D1-A255-0800362BDC02}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Body` | `Object` | read-only | Returns the Body object for the referenced object. |
| `HoleGeometries` | [HoleGeometries*](HoleGeometries.md) | read-only | Returns the collection of HoleGeometry objects |
| `IsFacetBody` | `Boolean` | read-only |  |
| `Features` | [Features*](Features.md) | read-only | Returns the Features collection object for the referenced Model. |
| `TrimSurfaces` | [TrimSurfaces*](TrimSurfaces.md) | read-only | Returns the TrimSurfaces collection. |
| `ExtendSurfaces` | [ExtendSurfaces*](ExtendSurfaces.md) | read-only | Returns the ExtendSurfaces collection. |
| `DeleteFaces` | [DeleteFaces*](DeleteFaces.md) | read-only | Represents a collection of delete face objects. |
| `SplitCurves` | [SplitCurves*](SplitCurves.md) | read-only | Returns the SplitCurves collection. |
| `ModelRecomputeEvents` | [ModelRecomputeEvents*](../SolidEdgeFramework/ModelRecomputeEvents.md) | read-only | Returns the ModelRecomputeEvents object for the referenced Model object. |
| `Rounds` | [Rounds*](Rounds.md) | read-only | Returns the Rounds collection object for the referenced Model. |
| `PartingSplits` | [PartingSplits*](PartingSplits.md) | read-only | Returns the PartingSplits collection. |
| `Threads` | [Threads*](Threads.md) | read-only | Returns the Threads collection object for the referenced Model. |
| `SplitFaces` | [SplitFaces*](SplitFaces.md) | read-only | Returns the SplitFaces collection. |
| `ResizeHoles` | [ResizeHoles*](ResizeHoles.md) | read-only |  |
| `ResizeRounds` | [ResizeRounds*](ResizeRounds.md) | read-only |  |
| `ResizeBends` | [ResizeBends*](ResizeBends.md) | read-only |  |
| `FaceMoves` | [FaceMoves*](FaceMoves.md) | read-only |  |
| `FaceRotates` | [FaceRotates*](FaceRotates.md) | read-only |  |
| `FaceOffsets` | [FaceOffsets*](FaceOffsets.md) | read-only |  |
| `DeleteHoles` | [DeleteHoles*](DeleteHoles.md) | read-only | Represents a collection of delete hole objects. |
| `DeleteRegions` | [DeleteRegions*](DeleteRegions.md) | read-only | Represents a collection of Delete Region features |
| `DeleteBlends` | [DeleteBlends*](DeleteBlends.md) | read-only | Represents a collection of delete blend objects. |
| `OffsetEdges` | [OffsetEdges*](OffsetEdges.md) | read-only | Returns the OffsetEdges collection. |
| `Unions` | [Unions*](Unions.md) | read-only |  |
| `Subtracts` | [Subtracts*](Subtracts.md) | read-only |  |
| `Intersects` | [Intersects*](Intersects.md) | read-only |  |
| `Splits` | [Splits*](Splits.md) | read-only |  |
| `BodyName` | `String` | read/write |  |
| `IsBodyActive` | `Boolean` | read-only |  |
| `RedefineFaces` | [RedefineFaces*](RedefineFaces.md) | read-only |  |
| `IntersectSurfaces` | [IntersectSurfaces*](IntersectSurfaces.md) | read-only |  |
| `IsBodyReplaceable` | `Boolean` | read-only |  |
| `IsBodyOptimized` | `Boolean` | read-only | Returns True if body is optimized |
| `BodyType` | [AddBodyTypeConstants](enums.md#addbodytypeconstants) | read-only |  |
| `IsMixedFacetBody` | `Boolean` | read-only | Returns true if body is mixed facet geometry |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SaveBody(FileName As String, [NewDocumentType As Variant], [ParasolidVersion As Variant])` | `void` | Saves the body of this model to the specified document in the specified format |
| `ActivateBody()` | `void` |  |
| `HealAndOptimizeBody(bHeal As Boolean, bOptimize As Boolean)` | `void` |  |
| `GetFaultsOfBody([out] NumPrimaryFaultGeometries As Long*, [out] PrimaryFaultGeometries As SAFEARRAY(Object)*, [out] NumSecondaryFaultGeometries As Long*, [out] SecondaryFaultGeometries As SAFEARRAY(Object)*, [out] FaultStates As SAFEARRAY(Long)*, [out] Positions As SAFEARRAY(Double)*)` | `void` |  |
| `GetSmallFacesOfBody(dFitInRadius As Double, [out] NumSmallFaces As Long*, [out] SmallFaces As SAFEARRAY(Object)*, [out] SizeOfSmallFaces As SAFEARRAY(Double)*)` | `void` |  |
| `GetSpikeFacesOfBody(dSpikeWidth As Double, [out] NumSpikeFaces As Long*, [out] SpikeFaces As SAFEARRAY(Object)*, [out] WidthOfSpikeFaces As SAFEARRAY(Double)*)` | `void` |  |
| `GetSliverFacesOfBody(dSliverTolerance As Double, [out] NumSliverFaces As Long*, [out] SliverFaces As SAFEARRAY(Object)*, [out] WidthOfSliverFaces As SAFEARRAY(Double)*)` | `void` |  |
| `GetFacesByAreaOfBody(dAreaLessThan As Double, [out] NumFaces As Long*, [out] ByAreaFaces As SAFEARRAY(Object)*, [out] SurfaceAreaOfFaces As SAFEARRAY(Double)*)` | `void` |  |
| `GetShorterEdgesOfBody(dEdgeShorterThan As Double, [out] NumShorterEdges As Long*, [out] ShorterEdges As SAFEARRAY(Object)*, [out] EdgeLengthOfEdges As SAFEARRAY(Double)*)` | `void` |  |
| `ReplaceBody(FileName As String)` | `void` |  |
| `ReplaceBodyByTag(BodyTag As Int)` | `void` |  |
| `HealAndOptimizeBodyEx(bHeal As Boolean, bOptimize As Boolean, bClean As Boolean, bFullBodyOptimize As Boolean, bReport As Boolean, FileName As String)` | `void` | Heal And Optimize Body |
| `HealAndOptimizeWithMeshOptions(bHeal As Boolean, bOptimize As Boolean, bClean As Boolean, bFullBodyOptimize As Boolean, bReport As Boolean, FileName As String, bDeleteFacets As Boolean, bFillHoles As Boolean, eFillHoleTypes As FillHoleType)` | `void` | Heal and optimize with delete and fill mesh option |
| `SyncLinearMove(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, MoveConnectedFaceType As MoveConnectedFaceTypes, MovePrecedenceType As MovePrecedenceConstants, StartKeyPtObj As Object, StartPtX As Double, StartPtY As Double, StartPtZ As Double, DirectionX As Double, DirectionY As Double, DirectionZ As Double, ExtentKeyPtObj As Object, ExtentDistance As Double, bCopy As Boolean, bDetach As Boolean)` | `void` | Linear move of synchronous faces |
| `SyncPlanarMove(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, MoveConnectedFaceType As MoveConnectedFaceTypes, MovePrecedenceType As MovePrecedenceConstants, PlaneNormalX As Double, PlaneNormalY As Double, PlaneNormalZ As Double, StartKeyPtObj As Object, StartPtX As Double, StartPtY As Double, StartPtZ As Double, DirectionX As Double, DirectionY As Double, DirectionZ As Double, ExtentKeyPtObj As Object, ExtentDistance As Double, bCopy As Boolean, bDetach As Boolean)` | `void` | Planar move of synchronous faces |
| `SyncRotate(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, MoveConnectedFaceType As MoveConnectedFaceTypes, MovePrecedenceType As MovePrecedenceConstants, AxisStartKeyPtObj As Object, AxisStartPtX As Double, AxisStartPtY As Double, AxisStartPtZ As Double, AxisEndKeyPtObj As Object, AxisEndPtX As Double, AxisEndPtY As Double, AxisEndPtZ As Double, RotationAngle As Double, bCopy As Boolean, bDetach As Boolean)` | `void` | Rotate synchronous faces |
| `CageScale(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, ScaleCenterX As Double, ScaleCenterY As Double, ScaleCenterZ As Double, Direction1X As Double, Direction1Y As Double, Direction1Z As Double, Direction2X As Double, Direction2Y As Double, Direction2Z As Double, Direction3X As Double, Direction3Y As Double, Direction3Z As Double, ScaleValue1 As Double, ScaleValue2 As Double, ScaleValue3 As Double)` | `void` |  |
| `GetSubdivisionLiftSegmentCount(eDragType As SubdivisionDragTypeConstants)` | `Int` | Sets Subdivision Lift Segment Count |
| `SetSubdivisionLiftSegmentCount(eDragType As SubdivisionDragTypeConstants, nSegmentCount As Int)` | `void` | Sets Subdivision Lift Segment Count |
| `SyncRadiate(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, RadiateValue As Double, bRadiateAllCoAxialFaces As Boolean, [nNumberOfMovingGroups As Int*], [MovingGroupPositions As SAFEARRAY(Double)*], [NumberOfEntitiesInEachMovingGroup As SAFEARRAY(Long)*], [MovingGroupEntities As SAFEARRAY(Object)*])` | `void` | Radiates cylindrical ,spherical ,conical and toroidal geometry |
| `CageOffset(NumOfObjects As Long, psaObjects As SAFEARRAY(Object)*, OffsetValue As Double, CageOffsetType As CageOffsetTypes, nSegmentCount As Int)` | `void` |  |
