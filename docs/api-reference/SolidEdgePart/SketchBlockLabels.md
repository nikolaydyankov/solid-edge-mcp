<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SketchBlockLabels

## SketchBlockLabels

*dispinterface* · `{68ECD1D3-F0D4-488D-8359-B358E8D91524}`

Returns the BlockLabels collection.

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
| `Item(index As Variant)` | [SketchBlockLabel*](SketchBlockLabel.md) | The items in a collection. |
| `Add(Name As String, Value As String, Description As String, xOrigin As Double, yOrigin As Double, OriginLoc As BlockLabelOriginLocationConstants, VisibleInOccurrence As Boolean, Global As Boolean, Prompt As Boolean, PositionLocked As Boolean, dAngle As Double)` | [SketchBlockLabel*](SketchBlockLabel.md) | Adds an occurrence of the referenced object. |
