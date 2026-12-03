<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Decals

## Decals

*dispinterface* · `{0C5AAD4D-7F10-46E4-A087-C86A8914F058}`

Represents a collection of Decal objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Decal*](Decal.md) | The items in a collection. |
| `AddByPlanarProjection(Image As Object, NumFaces As Long, Faces As SAFEARRAY(Object)*)` | [Decal*](Decal.md) | Adds a Decal using the planar projection mapping type. |
| `AddByLabel(Image As Object, Face As Object)` | [Decal*](Decal.md) | Adds a Decal using the label mapping type. |
