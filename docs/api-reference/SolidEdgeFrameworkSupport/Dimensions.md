<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Dimensions

## Dimensions

*dispinterface* · `{630DF5A0-2211-11CE-9B15-08003601CEDF}`

A collection of Dimension objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Constraint` | `Boolean` | read/write | Sets and returns the Constraint property for the referenced dimension object. |
| `AxisMode` | [DimAxisModeConstants](enums.md#dimaxismodeconstants) | read/write | Sets and returns the axis mode from which the Dimension measurement axis is found. |
| `AngleCompliment` | `Boolean` | read/write | Specifies whether or not the referenced dimension measures the compliment value. |
| `Plane` *(hidden)* | `Object` | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Style` | [DimensionStyle*](DimensionStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `Axis` | `Object` | read/write | Sets and returns the object used as the axis for the referenced object. It must be a line. |
| `DimInitData` | [DimInitData*](DimInitData.md) | read-only | Initialization data object used for creating a new dimension using the AddDimension() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Dimension*](Dimension.md) | The items in a collection. |
| `AddLength(Object As Object)` | [Dimension*](Dimension.md) | Creates a dimension to measure the length of the input object, which may be a line or an arc or a curve. |
| `AddAngle(Object As Object)` | [Dimension*](Dimension.md) | Creates a dimension to measure the angle of a line or an arc. |
| `AddRadius(Object As Object)` | [Dimension*](Dimension.md) | Creates a dimension to measure the radius of a Circle2d or an Arc2d object. |
| `AddRadialDiameter(Object As Object)` | [Dimension*](Dimension.md) | Creates a dimension to measure the radial diameter of a Circle2d or Arc2d object. |
| `AddCircularDiameter(Object As Object)` | [Dimension*](Dimension.md) | Creates a dimension to measure the circular diameter of a circle or arc object. |
| `AddSymmetricalDiameter(Object1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, Object2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean)` | [Dimension*](Dimension.md) | Adds a symmetrical diameter dimension to measure distance between two objects. |
| `AddDistanceBetweenObjects(Object1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, Object2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean)` | [Dimension*](Dimension.md) | Creates a dimension to measure distance between two specified objects. |
| `AddDistanceObjectToIntersection(Object1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, Object21 As Object, x21 As Double, y21 As Double, z21 As Double, Object22 As Object, x22 As Double, y22 As Double, z22 As Double)` | [Dimension*](Dimension.md) | Adds a dimension from a key point on an object to an intersection. |
| `AddDistanceIntersectionToObject(Object11 As Object, x11 As Double, y11 As Double, z11 As Double, Object12 As Object, x12 As Double, y12 As Double, z12 As Double, Object2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean)` | [Dimension*](Dimension.md) | Adds a dimension from an intersection to a key point on an object. |
| `AddDistanceIntersectionToIntersection(Object11 As Object, x11 As Double, y11 As Double, z11 As Double, Object12 As Object, x12 As Double, y12 As Double, z12 As Double, Object21 As Object, x21 As Double, y21 As Double, z21 As Double, Object22 As Object, x22 As Double, y22 As Double, z22 As Double)` | [Dimension*](Dimension.md) | Adds a dimension to measure distance between two specified intersections. |
| `AddAngleBetweenObjects(ele1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, ele2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean)` | [Dimension*](Dimension.md) | Creates an angular dimension between two given elements. |
| `AddAngleBetween3Objects(ele1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, ele2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean, ele3 As Object, x3 As Double, y3 As Double, z3 As Double, keyPoint3 As Boolean)` | [Dimension*](Dimension.md) | Creates an angular dimension between three objects. |
| `AddCoordinateOrigin(Object As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | [Dimension*](Dimension.md) | Creates a Dimension object for the angular position of key points from a common origin. |
| `AddCoordinate(Obj1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, Obj2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean)` | [Dimension*](Dimension.md) | Creates a Dimension object for the angular position of key points from a common origin. |
| `ClearPlane()` | `void` | Clears any previously set plane object. |
| `ClearStyle()` | `void` | Clears any previously set style object. |
| `ClearAxis()` | `void` | Clears any previously set axis. |
| `AddChamfer(Object1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, Object2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean, valChamferMode As DimChamferModeConstants)` | [Dimension*](Dimension.md) | Creates a dimension to measure the angle and the setback of a chamfer. |
| `AddAngularCoordinateOrigin(Obj1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, Obj2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean, x3 As Double, y3 As Double, z3 As Double)` | [Dimension*](Dimension.md) | Creates a Dimension object for the position of key points or elements from a common origin. |
| `AddAngularCoordinate(Obj1 As Object, Obj2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean, x3 As Double, y3 As Double, z3 As Double, valAngCoordMode As DimAngularCoordnateOrientationConstants)` | [Dimension*](Dimension.md) | Creates a Dimension object for the position of key points or elements from a common origin. |
| `AddCoordinateOriginEx(Object As Object, x As Double, y As Double, z As Double, keyPoint1 As Boolean, x3 As Double, y3 As Double, z3 As Double)` | [Dimension*](Dimension.md) | Creates a Dimension object for the angular position of key points from a common origin. |
| `AddCoordinateEx(Obj1 As Object, Obj2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean, x3 As Double, y3 As Double, z3 As Double)` | [Dimension*](Dimension.md) | Creates a Dimension object for the angular position of key points from a common origin. |
| `AddDistanceBetweenObjectsEX(Object1 As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, bTangent1 As Boolean, Object2 As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean, bTangent2 As Boolean)` | [Dimension*](Dimension.md) |  |
| `AddDimension(DimInitData As DimInitData*)` | [Dimension*](Dimension.md) | Creates a dimension. For creating PMI dimensions a plane must be set (XY plane is the default). The type of the dimension, the number of parents, and the collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of dimensions. |
