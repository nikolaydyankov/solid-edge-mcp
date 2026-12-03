<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / DeleteFaces

## DeleteFaces

*dispinterface* · `{316F9D36-1ABE-11D4-A9A5-00C04F79B2B4}`

Represents a collection of Delete Face features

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
| `Item(index As Variant)` | [DeleteFace*](DeleteFace.md) | The items in a collection. |
| `Add(FaceSetToDelete As Object)` | [DeleteFace*](DeleteFace.md) | Adds an occurrence of the referenced object. |
| `AddNoHeal(FaceSetToDelete As Object)` | [DeleteFace*](DeleteFace.md) | Adds delete face feature with no heal option |
| `DeleteVoidFaces(NumOfBodies As Long, BodyArray As SAFEARRAY(Object)*)` | `void` | Delete internal void faces of bodies |
