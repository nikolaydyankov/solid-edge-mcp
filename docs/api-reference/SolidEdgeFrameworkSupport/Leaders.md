<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Leaders

## Leaders

*dispinterface* · `{3F6E35B0-9044-11CE-93F4-080036373002}`

A collection of Leader objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Plane` | `Object` | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Style` | [DimensionStyle*](DimensionStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `AnnotInitData` | [AnnotInitData*](AnnotInitData.md) | read-only | Initialization data object used for creating a new Leader using the AddLeader() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Leader*](Leader.md) | The items in a collection. |
| `Add(x1 As Double, y1 As Double, z1 As Double, x2 As Double, y2 As Double, z2 As Double)` | [Leader*](Leader.md) | Adds an occurrence of the referenced object. |
| `AddByConnect(ConnectObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint As Boolean, x2 As Double, y2 As Double, z2 As Double)` | [Leader*](Leader.md) | Creates a Leader object for a specified dimensioning object. |
| `AddByTerminator(TerminatorObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, x2 As Double, y2 As Double, z2 As Double)` | [Leader*](Leader.md) | Creates a Leader or annotation object with a Leader. |
| `AddByTerminatorConnect(TerminatorObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean, ConnectObject As Object, x2 As Double, y2 As Double, z2 As Double, keyPoint2 As Boolean)` | [Leader*](Leader.md) | Adds a leader to an existing dimensioning or annotation object. |
| `ClearPlane()` | `void` | Clears any previously set plane object. |
| `ClearStyle()` | `void` | Clears any previously set style object. |
| `AddLeader(AnnotInitData As AnnotInitData*, x As Double, y As Double, z As Double)` | [Leader*](Leader.md) | Creates a Leader. For creating PMI Leaders a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of Leader. |
