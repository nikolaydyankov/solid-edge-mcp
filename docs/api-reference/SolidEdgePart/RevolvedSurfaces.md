<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RevolvedSurfaces

## RevolvedSurfaces

*dispinterface* · `{59B65100-90EA-11D1-A24E-0800362BDC02}`

Represents a collection of RevolvedSurface objects.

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
| `Item(index As Variant)` | [RevolvedSurface*](RevolvedSurface.md) | The items in a collection. |
| `AddFinite(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, [ProfilePlaneSide As Variant], [AngleofRevolution As Variant], [WantEndCaps As Boolean])` | [RevolvedSurface*](RevolvedSurface.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteByKeyPoint(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, [ProfilePlaneSide As Variant], [WantEndCaps As Boolean])` | [RevolvedSurface*](RevolvedSurface.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
| `Add(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As RefAxis*, ExtentType1 As FeaturePropertyConstants, ExtentSide1 As FeaturePropertyConstants, FiniteAngle1 As Double, KeyPointOrTangentFace1 As Object, KeyPointFlags1 As KeyPointExtentConstants*, ExtentType2 As FeaturePropertyConstants, ExtentSide2 As FeaturePropertyConstants, FiniteAngle2 As Double, KeyPointOrTangentFace2 As Object, KeyPointFlags2 As KeyPointExtentConstants*, WantEndCaps As Boolean)` | [RevolvedSurface*](RevolvedSurface.md) | Adds an occurrence of the referenced object. |
| `AddFiniteSync(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As Object, [ProfilePlaneSide As Variant], [AngleofRevolution As Variant], [WantEndCaps As Boolean])` | [RevolvedSurface*](RevolvedSurface.md) | Adds a 3-D feature object to an object collection. |
| `AddFiniteByKeyPointSync(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As Object, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, [ProfilePlaneSide As Variant], [WantEndCaps As Boolean])` | [RevolvedSurface*](RevolvedSurface.md) | Adds or removes material from a feature starting at a specified surface and extending to a specified keypoint. |
| `AddSync(NumberOfProfiles As Long, ProfileArray As SAFEARRAY(Object)*, RefAxis As Object, ExtentType1 As FeaturePropertyConstants, ExtentSide1 As FeaturePropertyConstants, FiniteAngle1 As Double, KeyPointOrTangentFace1 As Object, KeyPointFlags1 As KeyPointExtentConstants*, ExtentType2 As FeaturePropertyConstants, ExtentSide2 As FeaturePropertyConstants, FiniteAngle2 As Double, KeyPointOrTangentFace2 As Object, KeyPointFlags2 As KeyPointExtentConstants*, WantEndCaps As Boolean)` | [RevolvedSurface*](RevolvedSurface.md) | Adds an occurrence of the referenced object. |
