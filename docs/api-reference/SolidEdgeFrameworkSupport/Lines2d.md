<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Lines2d

## Lines2d

*dispinterface* · `{92486641-EC57-11CD-BB2E-08003601BDA9}`

A collection of Line2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Line2d*](Line2d.md) | The items in a collection. |
| `AddBy2Points(x1 As Double, y1 As Double, x2 As Double, y2 As Double)` | [Line2d*](Line2d.md) | Creates a text box by specifying the diagonal points of the text box. |
| `AddByPointAngleLength(x As Double, y As Double, Angle As Double, Length As Double)` | [Line2d*](Line2d.md) | Creates a Line2d object by specifying a start point, an angle, and a length. |
| `AddAsChamfer(Obj1 As Object, Obj2 As Object, xDirection As Double, yDirection As Double, SetBackA As Double, SetBackB As Double)` | [Line2d*](Line2d.md) | Creates a Line2d object that connects two intersecting objects. |
