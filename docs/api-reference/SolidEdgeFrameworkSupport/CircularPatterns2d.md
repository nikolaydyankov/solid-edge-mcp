<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / CircularPatterns2d

## CircularPatterns2d

*dispinterface* · `{7F943B1D-4EB5-11D2-A479-080036ECF202}`

A collection of CircularPattern2d objects.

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
| `Item(Index As Variant)` | [CircularPattern2d*](CircularPattern2d.md) | The items in a collection. |
| `AddByCircle(CenterX As Double, CenterY As Double, StartX As Double, StartY As Double, Orientation As Geom2dOrientationConstants, OffsetType As PatternOffsetTypeConstants, Count As Long, AngularSpacing As Double)` | [CircularPattern2d*](CircularPattern2d.md) | Creates a CircularPattern2d object by specifying a center point and point on the circle at which the pattern is to begin. |
| `AddByArc(CenterX As Double, CenterY As Double, StartX As Double, StartY As Double, SweepAngle As Double, Orientation As Geom2dOrientationConstants, OffsetType As PatternOffsetTypeConstants, Count As Long, AngularSpacing As Double)` | [CircularPattern2d*](CircularPattern2d.md) | Uses an arc definition (center point, start point, and sweep) to create a CircularPattern2d object. |
| `AddByCircleEx(GeomArray As SAFEARRAY(Variant)*, NumOfElements As Long, CenterX As Double, CenterY As Double, StartX As Double, StartY As Double, Orientation As Geom2dOrientationConstants, OffsetType As PatternOffsetTypeConstants, Count As Long, AngularSpacing As Double)` | [CircularPattern2d*](CircularPattern2d.md) | Creates a CircularPattern2d object by specifying geometry, center point and point on the circle at which the pattern is to begin. |
| `AddByArcEx(GeomArray As SAFEARRAY(Variant)*, NumOfElements As Long, CenterX As Double, CenterY As Double, StartX As Double, StartY As Double, SweepAngle As Double, Orientation As Geom2dOrientationConstants, OffsetType As PatternOffsetTypeConstants, Count As Long, AngularSpacing As Double)` | [CircularPattern2d*](CircularPattern2d.md) | Uses geometry and an arc definition (center point, start point, and sweep) to create a CircularPattern2d object. |
