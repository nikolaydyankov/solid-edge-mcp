<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ExtrudedSurfaces

## ExtrudedSurfaces

*dispinterface* · `{02F3BAB0-90EA-11D1-A24E-0800362BDC02}`

Represents a collection of ExtrudedSurface objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [ExtrudedSurface*](ExtrudedSurface.md) | The items in a collection. |
| `AddFinite(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, Depth As Double, [WantEndCaps As Boolean])` | [ExtrudedSurface*](ExtrudedSurface.md) | Adds a 3-D feature object to an object collection. |
| `AddFromTo(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, FromFaceOrRefPlane As Object, ToFaceOrRefPlane As Object, [WantEndCaps As Boolean])` | [ExtrudedSurface*](ExtrudedSurface.md) | Adds or removes material from a feature between specified surfaces or reference planes. |
| `AddFiniteByKeyPoint(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ProfilePlaneSide As FeaturePropertyConstants, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, [WantEndCaps As Boolean])` | [ExtrudedSurface*](ExtrudedSurface.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
| `Add(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, ExtentType1 As FeaturePropertyConstants, ExtentSide1 As FeaturePropertyConstants, FiniteDepth1 As Double, KeyPointOrTangentFace1 As Object, KeyPointFlags1 As KeyPointExtentConstants*, FromFaceOrRefPlane As Object, FromFaceOffsetSide As OffsetSideConstants, FromFaceOffsetDistance As Double, TreatmentType1 As TreatmentTypeConstants, TreatmentDraftSide1 As DraftSideConstants, TreatmentDraftAngle1 As Double, TreatmentCrownType1 As TreatmentCrownTypeConstants, TreatmentCrownSide1 As TreatmentCrownSideConstants, TreatmentCrownCurvatureSide1 As TreatmentCrownCurvatureSideConstants, TreatmentCrownRadiusOrOffset1 As Double, TreatmentCrownTakeOffAngle1 As Double, ExtentType2 As FeaturePropertyConstants, ExtentSide2 As FeaturePropertyConstants, FiniteDepth2 As Double, KeyPointOrTangentFace2 As Object, KeyPointFlags2 As KeyPointExtentConstants*, ToFaceOrRefPlane As Object, ToFaceOffsetSide As OffsetSideConstants, ToFaceOffsetDistance As Double, TreatmentType2 As TreatmentTypeConstants, TreatmentDraftSide2 As DraftSideConstants, TreatmentDraftAngle2 As Double, TreatmentCrownType2 As TreatmentCrownTypeConstants, TreatmentCrownSide2 As TreatmentCrownSideConstants, TreatmentCrownCurvatureSide2 As TreatmentCrownCurvatureSideConstants, TreatmentCrownRadiusOrOffset2 As Double, TreatmentCrownTakeOffAngle2 As Double, WantEndCaps As Boolean)` | [ExtrudedSurface*](ExtrudedSurface.md) | Adds an occurrence of the referenced object. |
| `AddByCurves(NumberOfCurves As Long, CurveArray As SAFEARRAY(Object)*, ExtentType1 As FeaturePropertyConstants, ExtentSide1 As FeaturePropertyConstants, FiniteDepth1 As Double, KeyPointOrTangentFace1 As Object, KeyPointFlags1 As KeyPointExtentConstants*, FromFaceOrRefPlane As Object, FromFaceOffsetSide As OffsetSideConstants, FromFaceOffsetDistance As Double, TreatmentType1 As TreatmentTypeConstants, TreatmentDraftSide1 As DraftSideConstants, TreatmentDraftAngle1 As Double, TreatmentCrownType1 As TreatmentCrownTypeConstants, TreatmentCrownSide1 As TreatmentCrownSideConstants, TreatmentCrownCurvatureSide1 As TreatmentCrownCurvatureSideConstants, TreatmentCrownRadiusOrOffset1 As Double, TreatmentCrownTakeOffAngle1 As Double, ExtentType2 As FeaturePropertyConstants, ExtentSide2 As FeaturePropertyConstants, FiniteDepth2 As Double, KeyPointOrTangentFace2 As Object, KeyPointFlags2 As KeyPointExtentConstants*, ToFaceOrRefPlane As Object, ToFaceOffsetSide As OffsetSideConstants, ToFaceOffsetDistance As Double, TreatmentType2 As TreatmentTypeConstants, TreatmentDraftSide2 As DraftSideConstants, TreatmentDraftAngle2 As Double, TreatmentCrownType2 As TreatmentCrownTypeConstants, TreatmentCrownSide2 As TreatmentCrownSideConstants, TreatmentCrownCurvatureSide2 As TreatmentCrownCurvatureSideConstants, TreatmentCrownRadiusOrOffset2 As Double, TreatmentCrownTakeOffAngle2 As Double, WantEndCaps As Boolean)` | [ExtrudedSurface*](ExtrudedSurface.md) | Add an extruded surface using curves. |
