<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartingSplits

## PartingSplits

*dispinterface* · `{1628E6B5-828E-4247-A067-4F6F590F05CE}`

A collection of PartingSplit objects.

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
| `Item(index As Variant)` | [PartingSplit*](PartingSplit.md) | The items in a collection. |
| `AddPartingSplit(PartingPlane As Object, NumberofEntities As Long, PartingFaces As SAFEARRAY(Object)*)` | [PartingSplit*](PartingSplit.md) | Adds an occurrence of the referenced object. |
