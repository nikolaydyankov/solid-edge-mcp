<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Lips

## Lips

*dispinterface* · `{C6CFDB33-C7C7-11D2-BD97-08003641AB02}`

A collection of Lip objects.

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
| `Item(index As Variant)` | [Lip*](Lip.md) | The items in a collection. |
| `Add(NumberOfEdges As Int, Edges As SAFEARRAY(Object)*, SideFace As Object, CapFace As Object, Width As Double, Height As Double, [Type As Variant])` | [Lip*](Lip.md) | Adds an occurrence of the referenced object. |
