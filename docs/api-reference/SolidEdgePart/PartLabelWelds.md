<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartLabelWelds

## PartLabelWelds

*dispinterface* · `{3B5B2564-9792-49D7-A671-D4ED0331B117}`

A collection of LabelWeld objects.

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
| `Item(index As Variant)` | [PartLabelWeld*](PartLabelWeld.md) | The items in a collection. |
| `Add(NumberOfEdges As Long, Edges As SAFEARRAY(Object)*, PartLabelWeldDataObject As LabelWeldData*, [CrossSectionArea As Variant])` | [PartLabelWeld*](PartLabelWeld.md) | Adds an occurrence of the referenced object. |
