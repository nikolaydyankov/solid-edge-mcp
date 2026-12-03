<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / HelicalCurves

## HelicalCurves

*dispinterface* · `{DD979385-E880-4D4E-863E-346A0FCD0A58}`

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
| `Item(index As Variant)` | [HelicalCurve*](HelicalCurve.md) |  |
| `AddSingleSectionCurve(AxisElement As Object, NumPoints As Long, PointTypeConstantsArray As SAFEARRAY(PointTypeConstants)*, VertexArray As SAFEARRAY(Object)*, posArray As SAFEARRAY(Double)*, BasePlane As Object, RightHanded As Boolean, Helicalcurvemethod As HelicalCurveMethodType, TaperType As HelicalCurveTaperByType, Outward As Boolean, StartAtFirstPoint As Boolean, DirectionStartToEnd As Boolean, StartDiameter As Double, EndDiameter As Double, TaperAngle As Double, Height As Double, Turns As Double, StartPitch As Double, EndPitch As Double)` | [HelicalCurve*](HelicalCurve.md) |  |
| `AddMultiSectionCurve(AxisElement As Object, NumPoints As Long, PointTypeConstantsArray As SAFEARRAY(PointTypeConstants)*, VertexArray As SAFEARRAY(Object)*, posArray As SAFEARRAY(Double)*, BasePlane As Object, RightHanded As Boolean, Helicalcurvemethod As HelicalCurveMethodType, TaperType As HelicalCurveTaperByType, Outward As Boolean, StartAtFirstPoint As Boolean, DirectionStartToEnd As Boolean, NumSections As Long, DiameterArr As SAFEARRAY(Double)*, HeightArr As SAFEARRAY(Double)*, TurnsArr As SAFEARRAY(Double)*, PitchArr As SAFEARRAY(Double)*)` | [HelicalCurve*](HelicalCurve.md) |  |
| `AddSpiralCurve(AxisElement As Object, NumPoints As Long, PointTypeConstantsArray As SAFEARRAY(PointTypeConstants)*, VertexArray As SAFEARRAY(Object)*, posArray As SAFEARRAY(Double)*, BasePlane As Object, RightHanded As Boolean, Spiralcurvemethod As SpiralCurveMethodType, Outward As Boolean, StartAtFirstPoint As Boolean, StartDiameter As Double, EndDiameter As Double, Turns As Double, RadialPitch As Double)` | [HelicalCurve*](HelicalCurve.md) |  |
