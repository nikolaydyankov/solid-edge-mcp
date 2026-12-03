<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / FeatureControlFrames

## FeatureControlFrames

*dispinterface* · `{2EBB2A95-C806-11CE-BB17-080036776C02}`

A collection of FeatureControlFrame objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Plane` | `Object` | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Style` | [DimensionStyle*](DimensionStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `DataSet` | [FeatureControlFrameDataSet*](FeatureControlFrameDataSet.md) | read/write | Sets and returns a previously saved set of property settings to apply to newly created annotation objects. |
| `AnnotInitData` | [AnnotInitData*](AnnotInitData.md) | read-only | Initialization data object used for creating a new FeatureControlFrame using the AddFeatureControlFrame() API. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [FeatureControlFrame*](FeatureControlFrame.md) | The items in a collection. |
| `Add(x As Double, y As Double, z As Double)` | [FeatureControlFrame*](FeatureControlFrame.md) | Adds an occurrence of the referenced object. |
| `AddByTerminator(TerminatorObject As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | [FeatureControlFrame*](FeatureControlFrame.md) | Creates a Leader or annotation object with a Leader. |
| `ClearPlane()` | `void` | Clears any previously set plane object. |
| `ClearStyle()` | `void` | Clears any previously set style object. |
| `ClearDataSet()` | `void` | Restores the property settings applied to existing annotation objects. |
| `AddFeatureControlFrame(AnnotInitData As AnnotInitData*)` | [FeatureControlFrame*](FeatureControlFrame.md) | Creates a FeatureControlFrame. For creating PMI FeatureControlFrame a plane must be set (XY plane is the default). The collection object from which it is derived (sheet/profile2d/PMI) dictate the creation of FeatureControlFrame. |
