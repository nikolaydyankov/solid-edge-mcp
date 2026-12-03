<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyDrivenPartFeaturesExtrudedCutout

## AssemblyDrivenPartFeaturesExtrudedCutout

*dispinterface* · `{ACAB90CD-5BD7-4B44-AE91-8C465BA65249}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Name` | `String` | read/write |  |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only |  |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only |  |
| `FacesByRay(Xorigin As Double, Yorigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only |  |
| `Suppress` | `Boolean` | read/write |  |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](../SolidEdgePart/enums.md#featurestatusconstants) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetDepth()` | `Double` |  |
| `SetDepth(nDepth As Double)` | `void` |  |
| `GetExtentSide()` | [FeaturePropertyConstants](../SolidEdgePart/enums.md#featurepropertyconstants) |  |
| `SetExtentSide(ExtentSide As FeaturePropertyConstants)` | `void` |  |
| `GetExtentType()` | [FeaturePropertyConstants](../SolidEdgePart/enums.md#featurepropertyconstants) |  |
| `SetExtentType(ExtentType As FeaturePropertyConstants)` | `void` |  |
| `GetProfileSide()` | [FeaturePropertyConstants](../SolidEdgePart/enums.md#featurepropertyconstants) |  |
| `SetProfileSide(profileSide As FeaturePropertyConstants)` | `void` |  |
| `GetProfiles([out] NumProfiles As Long*, [out] ppProfiles As SAFEARRAY(IUnknown)*)` | `void` |  |
| `SetProfiles(NumProfiles As Long, pProfiles As SAFEARRAY(IUnknown))` | `void` |  |
| `SetFromPlane(FromPlane As IUnknown)` | `void` |  |
| `GetFromPlane()` | `IUnknown` |  |
| `SetToPlane(ToPlane As IUnknown)` | `void` |  |
| `GetToPlane()` | `IUnknown` |  |
| `SetScopeParts(NumScopeParts As Long, pScopeParts As SAFEARRAY(IUnknown))` | `void` |  |
| `GetScopeParts([out] NumScopeParts As Long*, [out] pScopeParts As SAFEARRAY(IUnknown)*)` | `void` |  |
| `Range([out] X1 As Double*, [out] Y1 As Double*, [out] Z1 As Double*, [out] X2 As Double*, [out] Y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` |  |
| `RollToFeature()` | `void` |  |
| `GetPartFeatures([out] NumFeatures As Long*, [out] ppFeatures As SAFEARRAY(IUnknown)*)` | `void` |  |
