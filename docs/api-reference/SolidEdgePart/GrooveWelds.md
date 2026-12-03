<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GrooveWelds

## GrooveWelds

*dispinterface* · `{4B6B1DEC-0A0C-44F1-B058-EAC9B82F203A}`

Represents a collection of GrooveWeld objects.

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
| `Item(index As Variant)` | [GrooveWeld*](GrooveWeld.md) | The items in a collection. |
| `Add(BaseFaces As Object, TargetFaces As Object, BaseTopEdges As Object, BaseBottomEdges As Object, TargetTopEdges As Object, TargetBottomEdges As Object, StartVertex As Object, TopCapMethod As FeaturePropertyConstants, BottomCapMethod As FeaturePropertyConstants, StartCapMethod As FeaturePropertyConstants, EndCapMethod As FeaturePropertyConstants, StartOffsetValue As Double, EndOffsetValue As Double, LabelWeldDataObject As LabelWeldData*)` | [GrooveWeld*](GrooveWeld.md) | Adds an occurrence of the referenced object. |
