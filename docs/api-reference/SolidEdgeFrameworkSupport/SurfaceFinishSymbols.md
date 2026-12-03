<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / SurfaceFinishSymbols

## SurfaceFinishSymbols

*dispinterface* · `{92E76925-D3A0-11CE-BB2A-080036776C02}`

A collection of SurfaceFinishSymbol objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Plane` | `Object` | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Style` | [DimensionStyle*](DimensionStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `DataSet` | [SurfaceFinishSymbolDataSet*](SurfaceFinishSymbolDataSet.md) | write-only | Sets and returns a previously saved set of property settings to apply to newly created annotation objects. |
| `AnnotInitData` | [AnnotInitData*](AnnotInitData.md) | read-only | Initialization data object used for creating a new SurfaceFinishSymbol using the AddSurfaceFinishSymbol() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [SurfaceFinishSymbol*](SurfaceFinishSymbol.md) | The items in a collection. |
| `AddByTerminator(TerminatorObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean)` | [SurfaceFinishSymbol*](SurfaceFinishSymbol.md) | Creates a Leader or annotation object with a Leader. |
| `ClearPlane()` | `void` | Clears any previously set plane object. |
| `ClearStyle()` | `void` | Clears any previously set style object. |
| `ClearDataSet()` | `void` | Restores the property settings applied to existing annotation objects. |
| `AddSurfaceFinishSymbol(AnnotInitData As AnnotInitData*)` | [SurfaceFinishSymbol*](SurfaceFinishSymbol.md) | Creates a SurfaceFinishSymbol. For creating PMI SurfaceFinishSymbol a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of SurfaceFinishSymbol. |
