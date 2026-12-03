<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / OffsetEdges

## OffsetEdges

*dispinterface* · `{37A9D0B3-B799-4AC2-8262-375CEB7824AA}`

Offset Edges Automation Object.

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
| `Item(index As Variant)` | [OffsetEdge*](OffsetEdge.md) | The items in a collection. |
| `Add(pEdgeProxy As Object, pFaceProxy As Object, dOffsetDist As Double, eOffsetDir As FeaturePropertyConstants)` | `Object` | Add an offset edge |
