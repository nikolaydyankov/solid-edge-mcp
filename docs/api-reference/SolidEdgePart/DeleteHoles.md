<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / DeleteHoles

## DeleteHoles

*dispinterface* · `{BFB8E3D2-5375-11D4-A5CE-00C04FA154F6}`

Represents a collection of Delete Hole features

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
| `Item(index As Variant)` | [DeleteHole*](DeleteHole.md) | The items in a collection. |
| `Add(HoleTypeToDelete As HoleTypeToDeleteConstants, ThresholdHoleDiameter As Double)` | [DeleteHole*](DeleteHole.md) | Adds an occurrence of the referenced object. |
| `AddByFace(HoleToDelete As Object)` | [DeleteHole*](DeleteHole.md) | Delete holes by giving faces. |
