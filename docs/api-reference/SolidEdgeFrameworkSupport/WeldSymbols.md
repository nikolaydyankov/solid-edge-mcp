<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / WeldSymbols

## WeldSymbols

*dispinterface* · `{1690DD48-E132-11CE-BB3B-080036776C02}`

A collection of WeldSymbol objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Plane` | `Object` | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Style` | [DimensionStyle*](DimensionStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `DataSet` | [WeldSymbolDataSet*](WeldSymbolDataSet.md) | write-only | Sets and returns a previously saved set of property settings to apply to newly created annotation objects. |
| `AnnotInitData` | [AnnotInitData*](AnnotInitData.md) | read-only | Initialization data object used for creating a new WeldSymbol using the AddWeldSymbol() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [WeldSymbol*](WeldSymbol.md) | The items in a collection. |
| `Add(x1 As Double, y1 As Double, z1 As Double)` | [WeldSymbol*](WeldSymbol.md) | Adds an occurrence of the referenced object. |
| `AddByTerminator(TerminatorObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean)` | [WeldSymbol*](WeldSymbol.md) | Creates a Leader or annotation object with a Leader. |
| `ClearPlane()` | `void` | Clears any previously set plane object. |
| `ClearStyle()` | `void` | Clears any previously set style object. |
| `ClearDataSet()` | `void` | Restores the property settings applied to existing annotation objects. |
| `AddWeldSymbol(AnnotInitData As AnnotInitData*)` | [WeldSymbol*](WeldSymbol.md) | Creates a WeldSymbol. For creating PMI WeldSymbol a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of WeldSymbol. |
