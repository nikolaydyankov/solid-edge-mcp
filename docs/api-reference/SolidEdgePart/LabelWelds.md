<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / LabelWelds

## LabelWelds

*dispinterface* · `{BE7A0B1D-20A8-4232-90EB-4C32C7386FCC}`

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
| `Item(index As Variant)` | [LabelWeld*](LabelWeld.md) | The items in a collection. |
| `Add(NumberOfEdges As Long, Edges As SAFEARRAY(Object)*, LabelWeldDataObject As LabelWeldData*, [CrossSectionArea As Variant])` | [LabelWeld*](LabelWeld.md) | Adds an occurrence of the referenced object. |
