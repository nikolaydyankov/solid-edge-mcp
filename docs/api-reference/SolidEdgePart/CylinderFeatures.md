<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CylinderFeatures

## CylinderFeatures

*dispinterface* · `{50F100B7-9FD2-4A19-AF81-C69FA580C279}`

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
| `Item(index As Variant)` | [CylinderFeature*](CylinderFeature.md) | The items in a collection. |
| `AddByCenterAndRadius(x As Double, y As Double, z As Double, dRadius As Double, dDepth As Double, pPlane As Object, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [CylinderFeature*](CylinderFeature.md) | Add a cylinder by specifying the center point, radius, depth and plane for the underlying circular profile. |
| `AddCutoutByCenterAndRadius(x As Double, y As Double, z As Double, dRadius As Double, dDepth As Double, pPlane As Object, ProfileSide As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [ExtrudedCutout*](ExtrudedCutout.md) | Cylindrical cutout by specifying the center point, radius, depth and plane for the underlying circular profile. Returns ExtrudedCutout object. |
