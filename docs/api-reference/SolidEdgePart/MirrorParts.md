<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MirrorParts

## MirrorParts

*dispinterface* · `{694B1EFF-706B-11D3-BF5D-00C04F72E274}`

Represents a collection of MirrorPart objects.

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
| `Item(index As Variant)` | [MirrorPart*](MirrorPart.md) | The items in a collection. |
| `Add(MirrorPlane As Object)` | [MirrorPart*](MirrorPart.md) | Adds an occurrence of the referenced object. |
| `AddByBodies(MirrorPlane As Object, NumberOfBodies As Long, Bodies As SAFEARRAY(Object)*, RemoveOriginal As Boolean)` | [MirrorPart*](MirrorPart.md) | Adds an occurrence of the referenced object. |
