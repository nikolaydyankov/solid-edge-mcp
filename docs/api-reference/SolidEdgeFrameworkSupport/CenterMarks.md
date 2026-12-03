<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / CenterMarks

## CenterMarks

*dispinterface* · `{5C585AB1-F199-11CE-A93B-080036373002}`

A collection of CenterMark objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Plane` | `Object` | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Style` | [DimensionStyle*](DimensionStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `Axis` | `Object` | read/write | Sets and returns the object used as the axis for the referenced object. It must be a line. |
| `AnnotInitData` | [AnnotInitData*](AnnotInitData.md) | read-only | Initialization data object used for creating a new CenterMarks using the AddCenterMark() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [CenterMark*](CenterMark.md) | The items in a collection. |
| `Add(x As Double, y As Double, z As Double)` | [CenterMark*](CenterMark.md) | Adds an occurrence of the referenced object. |
| `AddByCenter(CenterObject As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | [CenterMark*](CenterMark.md) | Uses a center point to create a CenterMark, Ellipse2d, or EllipticalArc2d object. |
| `ClearPlane()` | `void` | Clears any previously set plane object. |
| `ClearStyle()` | `void` | Clears any previously set style object. |
| `ClearAxis()` | `void` | Clears any previously set axis. |
| `Add2PointCenterMark(Object1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, Object2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean, bHonorKeyPoints As Boolean)` | [CenterMark*](CenterMark.md) |  |
| `AddCenterMark(AnnotInitData As AnnotInitData*)` | [CenterMark*](CenterMark.md) | Creates a CenterMark. For creating PMI CenterMarks a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of CenterMark. |
