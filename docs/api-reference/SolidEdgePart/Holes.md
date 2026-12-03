<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Holes

## Holes

*dispinterface* · `{D972B90F-A413-11CE-818E-0800363A1E02}`

A collection of Hole objects.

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
| `Item(index As Variant)` | [Hole*](Hole.md) | The items in a collection. |
| `AddFinite(Profile As Profile*, ProfilePlaneSide As FeaturePropertyConstants, FiniteDepth As Double, Data As HoleData*)` | [Hole*](Hole.md) | Adds a 3-D feature object to an object collection. |
| `AddFromTo(Profile As Profile*, FromFaceOrRefPlane As Object, ToFaceOrRefPlane As Object, Data As HoleData*)` | [Hole*](Hole.md) | Adds or removes material from a feature between specified surfaces or reference planes. |
| `AddThroughNext(Profile As Profile*, ProfilePlaneSide As FeaturePropertyConstants, Data As HoleData*)` | [Hole*](Hole.md) | Adds or removes material from a feature starting at a specified surface and extending through the next closed intersection in the feature. |
| `AddThroughAll(Profile As Profile*, ProfilePlaneSide As FeaturePropertyConstants, Data As HoleData*)` | [Hole*](Hole.md) | Adds or removes material from a feature starting at a specified surface and extending through all surfaces in the feature. |
| `AddSync(NumberOfProfiles As Long, ProfilesArray As Variant, ProfilePlaneSide As FeaturePropertyConstants, ExtentType As FeaturePropertyConstants, FiniteDepth As Variant, Data As HoleData*)` | [Hole*](Hole.md) | Creates a Synchronous Hole feature in the model. |
| `RecognizeAndCreateHoleGroups(NumberofEntities As Long, EntityArray As SAFEARRAY(Object)*, [out] NumberOfHoles As Long*, [in,out] Holes As SAFEARRAY(Object)*)` | `void` | Recognizes and Creates a Synchronous Hole feature in the model. |
| `AddMultiBody(Profile As Profile*, ProfilePlaneSide As FeaturePropertyConstants, ExtentType As FeaturePropertyConstants, FiniteDepth As Double, KeyPointOrTangentFace As Object, KeyPointFlags As KeyPointExtentConstants*, FromFaceOrRefPlane As Object, ToFaceOrRefPlane As Object, Data As HoleData*, NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | [Hole*](Hole.md) | Adds an occurrence of the referenced object. |
| `AddSyncMultiBody(NumberOfProfiles As Long, ProfilesArray As Variant, ProfilePlaneSide As FeaturePropertyConstants, ExtentType As FeaturePropertyConstants, FiniteDepth As Variant, Data As HoleData*, NumberOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | [Hole*](Hole.md) | Adds an occurrence of the referenced object. |
| `AddFiniteEx(Profile As Profile*, ProfilePlaneSide As FeaturePropertyConstants, FiniteDepth As Double, Data As HoleData*, bPhysicalThread As Boolean)` | [Hole*](Hole.md) | Adds a 3-D Hole with Physical Thread feature object to an object collection. |
| `AddFromToEx(Profile As Profile*, FromFaceOrRefPlane As Object, ToFaceOrRefPlane As Object, Data As HoleData*, bPhysicalThread As Boolean)` | [Hole*](Hole.md) | Adds or removes material from a Hole with Physical Thread feature between specified surfaces or reference planes. |
| `AddThroughNextEx(Profile As Profile*, ProfilePlaneSide As FeaturePropertyConstants, Data As HoleData*, bPhysicalThread As Boolean)` | [Hole*](Hole.md) | Adds or removes material from a Hole with Physical Thread feature starting at a specified surface and extending through the next closed intersection in the feature. |
| `AddThroughAllEx(Profile As Profile*, ProfilePlaneSide As FeaturePropertyConstants, Data As HoleData*, bPhysicalThread As Boolean)` | [Hole*](Hole.md) | Adds or removes material from a Hole with Physical Thread feature starting at a specified surface and extending through all surfaces in the feature. |
| `AddSyncEx(NumberOfProfiles As Long, ProfilesArray As Variant, ProfilePlaneSide As FeaturePropertyConstants, ExtentType As FeaturePropertyConstants, FiniteDepth As Variant, Data As HoleData*, bPhysicalThread As Boolean)` | [Hole*](Hole.md) | Creates a Synchronous Hole with Physical Thread feature in the model. |
