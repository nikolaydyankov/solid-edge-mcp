<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RipEdges

## RipEdges

*dispinterface* · `{DBFD2361-E311-4227-92C5-25A253E1F9A5}`

A collection of RipEdge objects.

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
| `Item(index As Variant)` | [RipEdge*](RipEdge.md) | The items in a collection. |
| `Add(nEdgeNum As Long, EdgesArray As SAFEARRAY(Object)*)` | [RipEdge*](RipEdge.md) | Adds an occurrence of the referenced object. |
