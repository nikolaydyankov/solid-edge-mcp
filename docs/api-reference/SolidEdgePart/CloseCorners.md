<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CloseCorners

## CloseCorners

*dispinterface* · `{F27F3881-BA91-11D2-BD85-08003641AB02}`

A collection of CloseCorner objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [CloseCorner*](CloseCorner.md) | The items in a collection. |
| `Add(InputEdge As Object, [ClosureType As Variant], [TreatmentType As Variant], [TreatmentDiameter As Double], [CornerGap As Double], [OverlapRatio As Double], [Offset As Double], [RectWidth As Double], [CutAngle As Double])` | [CloseCorner*](CloseCorner.md) | Adds an occurrence of the referenced object. |
