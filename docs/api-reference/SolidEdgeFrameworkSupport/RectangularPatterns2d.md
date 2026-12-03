<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / RectangularPatterns2d

## RectangularPatterns2d

*dispinterface* · `{7F943B1B-4EB5-11D2-A479-080036ECF202}`

A collection of RectangularPattern2d objects.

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
| `Item(Index As Variant)` | [RectangularPattern2d*](RectangularPattern2d.md) | The items in a collection. |
| `Add(OriginX As Double, OriginY As Double, Width As Double, Height As Double, Angle As Double, OffsetType As PatternOffsetTypeConstants, XCount As Long, YCount As Long, XSpace As Double, YSpace As Double, [StaggerType As Variant], [StaggerOffset As Variant], [StaggerOffsetHalf As Variant], [StaggerIncludeLast As Variant])` | [RectangularPattern2d*](RectangularPattern2d.md) | Adds an occurrence of the referenced object. |
| `AddEx(GeomArray As SAFEARRAY(Variant)*, NumOfElements As Long, OriginX As Double, OriginY As Double, Width As Double, Height As Double, Angle As Double, OffsetType As PatternOffsetTypeConstants, XCount As Long, YCount As Long, XSpace As Double, YSpace As Double, [StaggerType As Variant], [StaggerOffset As Variant], [StaggerOffsetHalf As Variant], [StaggerIncludeLast As Variant])` | [RectangularPattern2d*](RectangularPattern2d.md) | Adds an occurrence of the referenced object. |
