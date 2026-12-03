<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RevolvedProtrusions

## RevolvedProtrusions

*dispinterface* · `{D972B907-A413-11CE-818E-0800363A1E02}`

A collection of RevolvedProtrusion objects.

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
| `Item(index As Variant)` | [RevolvedProtrusion*](RevolvedProtrusion.md) | The items in a collection. |
| `AddFinite(Profile As Profile*, RefAxis As RefAxis*, ProfileSide As FeaturePropertyConstants, [ProfilePlaneSide As Variant], [AngleofRevolution As Variant])` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteSync(Profile As Profile*, RefAxis As Object, ProfileSide As FeaturePropertyConstants, [ProfilePlaneSide As Variant], [AngleofRevolution As Variant])` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteByKeyPoint(Profile As Profile*, RefAxis As RefAxis*, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, ProfileSide As FeaturePropertyConstants, [ProfilePlaneSide As Variant])` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
| `AddFiniteByKeyPointSync(Profile As Profile*, RefAxis As Object, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, ProfileSide As FeaturePropertyConstants, [ProfilePlaneSide As Variant])` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
| `AddFiniteMulti(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, [ProfilePlaneSide As Variant], [AngleofRevolution As Variant])` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds a multi-profile 3-D feature object to an object collection. |
| `AddFiniteMultiSync(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As Object, [ProfilePlaneSide As Variant], [AngleofRevolution As Variant])` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds a multi-profile 3-D feature object to an object collection. |
| `AddFiniteByKeyPointMulti(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, [ProfilePlaneSide As Variant])` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds or removes material from a multi-profile feature starting at a specified surface and extending to a specified key point. |
| `AddFiniteByKeyPointMultiSync(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As Object, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, [ProfilePlaneSide As Variant])` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds or removes material from a multi-profile feature starting at a specified surface and extending to a specified key point. |
| `Add(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, ProfileSide As FeaturePropertyConstants, ExtentType1 As FeaturePropertyConstants, ExtentSide1 As FeaturePropertyConstants, FiniteAngle1 As Double, KeyPointOrTangentFace1 As Object, KeyPointFlags1 As KeyPointExtentConstants*, ExtentType2 As FeaturePropertyConstants, ExtentSide2 As FeaturePropertyConstants, FiniteAngle2 As Double, KeyPointOrTangentFace2 As Object, KeyPointFlags2 As KeyPointExtentConstants*)` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds an occurrence of the referenced object. |
| `AddSync(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As Object, ProfileSide As FeaturePropertyConstants, ExtentType1 As FeaturePropertyConstants, ExtentSide1 As FeaturePropertyConstants, FiniteAngle1 As Double, KeyPointOrTangentFace1 As Object, KeyPointFlags1 As KeyPointExtentConstants*, ExtentType2 As FeaturePropertyConstants, ExtentSide2 As FeaturePropertyConstants, FiniteAngle2 As Double, KeyPointOrTangentFace2 As Object, KeyPointFlags2 As KeyPointExtentConstants*)` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds an occurrence of the referenced object. |
| `AddWithThinWall(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, ProfileSide As FeaturePropertyConstants, ExtentType1 As FeaturePropertyConstants, ExtentSide1 As FeaturePropertyConstants, FiniteAngle1 As Double, KeyPointOrTangentFace1 As Object, KeyPointFlags1 As KeyPointExtentConstants*, ExtentType2 As FeaturePropertyConstants, ExtentSide2 As FeaturePropertyConstants, FiniteAngle2 As Double, KeyPointOrTangentFace2 As Object, KeyPointFlags2 As KeyPointExtentConstants*, ThinWall As Boolean, AddEndCaps As Boolean, RemoveInsideMaterial As Boolean, Thickness As Double, ThicknessSide As FeaturePropertyConstants)` | [RevolvedProtrusion*](RevolvedProtrusion.md) | Adds an occurrence of the referenced object. |
