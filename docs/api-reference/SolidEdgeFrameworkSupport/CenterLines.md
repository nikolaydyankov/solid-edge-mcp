<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / CenterLines

## CenterLines

*dispinterface* · `{5C585AB3-F199-11CE-A93B-080036373002}`

A collection of CenterLine objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Plane` | `Object` | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Style` | [DimensionStyle*](DimensionStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `AnnotInitData` | [AnnotInitData*](AnnotInitData.md) | read-only | Initialization data object used for creating a new CenterLines using the AddCenterLine() or AddCenterArc() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [CenterLine*](CenterLine.md) | The items in a collection. |
| `Add(x1 As Double, y1 As Double, z1 As Double, x2 As Double, y2 As Double, z2 As Double)` | [CenterLine*](CenterLine.md) | Adds an occurrence of the referenced object. |
| `AddByStart(StartObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint As Boolean, x2 As Double, y2 As Double, z2 As Double)` | [CenterLine*](CenterLine.md) | Creates a CenterLine object from a point that starts at a specified object and terminates at a specified coordinate. |
| `AddByEnd(EndObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, x2 As Double, y2 As Double, z2 As Double)` | [CenterLine*](CenterLine.md) | Creates a CenterLine object from a specified point terminating at a specified object. |
| `AddByStartEnd(StartObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, EndObject As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean)` | [CenterLine*](CenterLine.md) | Creates a CenterLine object from a point that starts at a specified ojbect and terminates at another specified object. |
| `ClearPlane()` | `void` | Clears any previously set plane object. |
| `ClearStyle()` | `void` | Clears any previously set style object. |
| `AddBetweenTwoParallelLines(StartObject As Object, EndObject As Object)` *(hidden)* | [CenterLine*](CenterLine.md) | Creates a CenterLine object between two lines. Input lines do not need to be parallel. |
| `AddCenterArcBy3Points(StartObject As Object, Start_X As Double, Start_Y As Double, Start_Z As Double, Start_Keypoint As Boolean, EndObject As Object, End_X As Double, End_Y As Double, End_Z As Double, End_Keypoint As Boolean, CenterObject As Object, Center_X As Double, Center_Y As Double, Center_Z As Double, Center_Keypoint As Boolean)` | [CenterLine*](CenterLine.md) | Creates a CenterArc object using three input points. |
| `AddCenterArcBy2Arcs(StartObject As Object, EndObject As Object)` | [CenterLine*](CenterLine.md) | Creates a CenterArc object using two input concentric arcs. |
| `AddBetweenTwoLines(StartObject As Object, EndObject As Object)` | [CenterLine*](CenterLine.md) | Creates a CenterLine object between two lines. Input lines do not need to be parallel. |
| `AddCenterLine(AnnotInitData As AnnotInitData*, bIsBy2Lines As Long)` | [CenterLine*](CenterLine.md) | Creates a CenterLine. For creating PMI CenterLines a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of CenterLine. |
| `AddCenterArc(AnnotInitData As AnnotInitData*)` | [CenterLine*](CenterLine.md) | Creates a CenterArc. For creating PMI CenterArcs a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of CenterArc. |
| `AddCenterAxis(AnnotInitData As AnnotInitData*)` | [CenterLine*](CenterLine.md) | Creates a CenterAxis. For creating PMI CenterLines a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of CenterAxis. |
