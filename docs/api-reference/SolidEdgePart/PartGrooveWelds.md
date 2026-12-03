<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartGrooveWelds

## PartGrooveWelds

*dispinterface* · `{219C835F-8DEE-40E3-8DBF-5B91ACACF3CE}`

Represents a collection of PartGrooveWeld objects.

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
| `Item(index As Variant)` | [PartGrooveWeld*](PartGrooveWeld.md) | The items in a collection. |
| `Add(BaseFaces As Object, TargetFaces As Object, BaseTopEdges As Object, BaseBottomEdges As Object, TargetTopEdges As Object, TargetBottomEdges As Object, StartVertex As Object, TopCapMethod As FeaturePropertyConstants, BottomCapMethod As FeaturePropertyConstants, StartCapMethod As FeaturePropertyConstants, EndCapMethod As FeaturePropertyConstants, StartOffsetValue As Double, EndOffsetValue As Double, LabelWeldDataObject As LabelWeldData*)` | [PartGrooveWeld*](PartGrooveWeld.md) | Adds an occurrence of the referenced object. |
