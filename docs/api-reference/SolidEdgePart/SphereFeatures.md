<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SphereFeatures

## SphereFeatures

*dispinterface* · `{E8FD2C93-63F9-4A70-A359-C9FDAFD4C6D5}`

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
| `Item(index As Variant)` | [SphereFeature*](SphereFeature.md) | The items in a collection. |
| `AddByCenterAndRadius(x As Double, y As Double, z As Double, dRadius As Double, pPlane As Object, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, vbCreateLiveSection As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [SphereFeature*](SphereFeature.md) | Add a sphere by specifying the center point, radius, and plane for the underlying semi-circular profile. |
| `AddCutoutByCenterAndRadius(x As Double, y As Double, z As Double, dRadius As Double, pPlane As Object, ProfileSide As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, vbCreateLiveSection As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [RevolvedCutout*](RevolvedCutout.md) | Spherical cutout by specifying the center point, radius, and plane for the underlying semi-circular profile. Returns RevolvedCutout object. |
