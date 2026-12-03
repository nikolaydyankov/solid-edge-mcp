<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / DatumPoints

## DatumPoints

*dispinterface* · `{8D2252B7-4C0E-11D0-9B73-080036A8D302}`

A collection of DatumPoint objects.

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
| `AnnotInitData` | [AnnotInitData*](AnnotInitData.md) | read-only | Initialization data object used for creating a new DatumPoint using the AddDatumPoint() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [DatumPoint*](DatumPoint.md) | The items in a collection. |
| `Add(x1 As Double, y1 As Double, z1 As Double)` | [DatumPoint*](DatumPoint.md) | Adds an occurrence of the referenced object. |
| `AddByElement(TerminatorObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean)` | [DatumPoint*](DatumPoint.md) | Creates a DatumPoint object. |
| `ClearPlane()` | `void` | Clears any previously set plane object. |
| `ClearStyle()` | `void` | Clears any previously set style object. |
| `AddDatumPoint(AnnotInitData As AnnotInitData*)` | [DatumPoint*](DatumPoint.md) | Creates a DatumPoint. For creating PMI DatumPoints a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of DatumPoint. |
