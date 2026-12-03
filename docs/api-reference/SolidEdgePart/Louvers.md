<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Louvers

## Louvers

*dispinterface* · `{FF17E611-9715-11D2-99B6-080036947803}`

A collection of Louver objects.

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
| `Item(index As Variant)` | [Louver*](Louver.md) | The items in a collection. |
| `Add(Profile As Object, Depth As Double, DepthDirection As LouverFeatureConstants, Height As Double, HeightDirection As LouverFeatureConstants, [Type As Variant], [RoundType As Variant], [DieRadius As Variant], [DimensionType As Variant])` | [Louver*](Louver.md) | Adds an occurrence of the referenced object. |
| `AddSync(Face As Object, Origin As SAFEARRAY(Double)*, Orientation As SAFEARRAY(Double)*, Length As Double, Depth As Double, Height As Double, [Type As Variant], [RoundType As Variant], [DieRadius As Variant], [FeatureOriginOffsetX As Variant], [FeatureOriginOffsetY As Variant])` | [Louver*](Louver.md) | Adds an occurrence of the referenced object. |
