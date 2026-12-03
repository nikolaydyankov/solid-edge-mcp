<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFeaturesRevolvedProtrusion

## AssemblyFeaturesRevolvedProtrusion

*dispinterface* · `{376CCEF1-6450-4017-BD54-7BB624FCD2C8}`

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
| `FeatureType` | [FeatureTypeConstants](../SolidEdgePart/enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `AssemblyBody` | [AssemblyBody*](AssemblyBody.md) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetAngle()` | `Double` |  |
| `SetAngle(nAngle As Double)` | `void` |  |
| `GetReferenceAxis()` | `IUnknown` |  |
| `SetReferenceAxis(ReferenceAxis As IUnknown)` | `void` |  |
| `GetExtentSide()` | [FeaturePropertyConstants](../SolidEdgePart/enums.md#featurepropertyconstants) |  |
| `SetExtentSide(ExtentSide As FeaturePropertyConstants)` | `void` |  |
| `GetExtentType()` | [FeaturePropertyConstants](../SolidEdgePart/enums.md#featurepropertyconstants) |  |
| `SetExtentType(ExtentType As FeaturePropertyConstants)` | `void` |  |
| `GetProfileSide()` | [FeaturePropertyConstants](../SolidEdgePart/enums.md#featurepropertyconstants) |  |
| `SetProfileSide(profileSide As FeaturePropertyConstants)` | `void` |  |
| `GetProfiles([out] NumProfiles As Long*, [out] ppProfiles As SAFEARRAY(IUnknown)*)` | `void` |  |
| `SetProfiles(NumProfiles As Long, pProfiles As SAFEARRAY(IUnknown))` | `void` |  |
| `Range([out] X1 As Double*, [out] Y1 As Double*, [out] Z1 As Double*, [out] X2 As Double*, [out] Y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` |  |
| `RollToFeature()` | `void` |  |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
