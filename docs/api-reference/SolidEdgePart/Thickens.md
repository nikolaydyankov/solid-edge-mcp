<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Thickens

## Thickens

*dispinterface* · `{77422F63-DC4A-11D2-BDA5-08003641AB02}`

A collection of Thicken objects.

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
| `Item(index As Variant)` | [Thicken*](Thicken.md) | The items in a collection. |
| `Add(Side As FeaturePropertyConstants, offsetDistance As Double, NumberOfFaces As Long, Faces As SAFEARRAY(Object)*)` | [Thicken*](Thicken.md) |  |
| `AddSync(Side As FeaturePropertyConstants, dOffsetDistance As Double, Faces As SAFEARRAY(Object)*, Loop As FeatureLoopType)` | [Thicken*](Thicken.md) | Creates a Synchronous Thicken feature |
