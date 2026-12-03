<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ChangeBendAngles

## ChangeBendAngles

*dispinterface* · `{AF82D1B4-403F-4A6B-815D-EB6408CF88D3}`

A collection of Change Bend Angle object.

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
| `Item(index As Variant)` | [ChangeBendAngle*](ChangeBendAngle.md) | The items in a collection. |
| `Add(BendFace As Object, RefFace As Object, dAngle As Double)` | [ChangeBendAngle*](ChangeBendAngle.md) | Adds an occurrence of the referenced object. |
