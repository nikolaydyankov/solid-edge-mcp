<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BoxFeatures

## BoxFeatures

*dispinterface* · `{36C2770D-83F5-480C-90B0-172670FCA058}`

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
| `Item(index As Variant)` | [BoxFeature*](BoxFeature.md) | The items in a collection. |
| `AddByCenter(x As Double, y As Double, z As Double, dWidth As Double, dHeight As Double, dAngle As Double, dDepth As Double, pPlane As Object, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [BoxFeature*](BoxFeature.md) | Add a box by specifying the center point, width, height, angle, depth and plane for the underlying rectangular profile. |
| `AddByTwoPoints(x1 As Double, y1 As Double, Z1 As Double, x2 As Double, y2 As Double, Z2 As Double, dAngle As Double, dDepth As Double, pPlane As Object, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [BoxFeature*](BoxFeature.md) | Add a box by specifying two points, angle, depth and plane for the underlying rectangular profile. |
| `AddByThreePoints(x1 As Double, y1 As Double, Z1 As Double, x2 As Double, y2 As Double, Z2 As Double, x3 As Double, y3 As Double, z3 As Double, dDepth As Double, pPlane As Object, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [BoxFeature*](BoxFeature.md) | Add a box by specifying three points, depth and plane for the underlying rectangular profile. |
| `AddCutoutByCenter(x As Double, y As Double, z As Double, dWidth As Double, dHeight As Double, dAngle As Double, dDepth As Double, pPlane As Object, ProfileSide As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [ExtrudedCutout*](ExtrudedCutout.md) | Box cutout by specifying the center point, width, height, angle, depth and plane for the underlying rectangular profile. Returns ExtrudedCutout object. |
| `AddCutoutByTwoPoints(x1 As Double, y1 As Double, Z1 As Double, x2 As Double, y2 As Double, Z2 As Double, dAngle As Double, dDepth As Double, pPlane As Object, ProfileSide As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [ExtrudedCutout*](ExtrudedCutout.md) | Box cutout by specifying two points, angle, depth and plane for the underlying rectangular profile. Returns ExtrudedCutout object. |
| `AddCutoutByThreePoints(x1 As Double, y1 As Double, Z1 As Double, x2 As Double, y2 As Double, Z2 As Double, x3 As Double, y3 As Double, z3 As Double, dDepth As Double, pPlane As Object, ProfileSide As FeaturePropertyConstants, ExtentSide As FeaturePropertyConstants, vbKeyPointExtent As Boolean, pKeyPointObj As Object, pKeyPointFlags As KeyPointExtentConstants*)` | [ExtrudedCutout*](ExtrudedCutout.md) | Box cutout by specifying three points, depth and plane for the underlying rectangular profile. Returns ExtrudedCutout object. |
