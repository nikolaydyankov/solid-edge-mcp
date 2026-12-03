<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SubdivisionFeatures

## SubdivisionFeatures

*dispinterface* · `{E47C8CFF-B453-4604-BA91-07BCCBAA7486}`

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
| `Item(index As Variant)` | [SubdivisionFeature*](SubdivisionFeature.md) | The items in a collection. |
| `AddBox(Center As SAFEARRAY(Double)*, OrientationX As SAFEARRAY(Double)*, OrientationY As SAFEARRAY(Double)*, OrientationZ As SAFEARRAY(Double)*, Length As Double, Width As Double, Height As Double, SegmentsX As Long, SegmentsY As Long, SegmentsZ As Long)` | [SubdivisionFeature*](SubdivisionFeature.md) |  |
| `AddCylinder(Center As SAFEARRAY(Double)*, Orientation1 As SAFEARRAY(Double)*, Orientation2 As SAFEARRAY(Double)*, Orientation3 As SAFEARRAY(Double)*, Radius As Double, Height As Double, RadialSegments As Long, HeightSegments As Long)` | [SubdivisionFeature*](SubdivisionFeature.md) |  |
| `AddSphere(Center As SAFEARRAY(Double)*, OrientationX As SAFEARRAY(Double)*, OrientationY As SAFEARRAY(Double)*, OrientationZ As SAFEARRAY(Double)*, Length As Double, Width As Double, Height As Double, Level As Long)` | [SubdivisionFeature*](SubdivisionFeature.md) |  |
| `AddTorus(Center As SAFEARRAY(Double)*, OrientationX As SAFEARRAY(Double)*, OrientationY As SAFEARRAY(Double)*, OrientationZ As SAFEARRAY(Double)*, CrossSecRotationalAngle As Double, CrossSecRadius As Double, GuideProfileRadius As Double, RadialSegments As Long, CircularSegments As Long)` | [SubdivisionFeature*](SubdivisionFeature.md) |  |
