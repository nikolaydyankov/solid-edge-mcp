<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / GostWeldSymbols

## GostWeldSymbols

*dispinterface* · `{82FA3D95-215A-4B78-97BE-072EFE7C14BE}`

A collection of GOST WeldSymbol objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Plane` | `Object` | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Style` | [DimensionStyle*](DimensionStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `AnnotInitData` | [AnnotInitData*](AnnotInitData.md) | read-only | Initialization data object used for creating a new GostWeldSymbol using the AddGostWeldSymbol() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [GostWeldSymbol*](GostWeldSymbol.md) | The items in a collection. |
| `AddByTerminator(TerminatorObject As Object, x1 As Double, y1 As Double, z1 As Double, keyPoint1 As Boolean)` | [GostWeldSymbol*](GostWeldSymbol.md) | Creates a Leader or annotation object with a Leader. |
| `ClearPlane()` | `void` | Clears any previously set plane object. |
| `ClearStyle()` | `void` | Clears any previously set style object. |
| `AddGostWeldSymbol(AnnotInitData As AnnotInitData*)` | [GostWeldSymbol*](GostWeldSymbol.md) | Creates a GostWeldSymbol. For creating PMI GostWeldSymbol a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of GostWeldSymbol. |
