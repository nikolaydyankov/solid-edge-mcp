<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / DelSMFaces

## DelSMFaces

*dispinterface* · `{44E2E5BA-8A24-4727-9095-C3DD02B6AFEC}`

A collection of Delete Sheet Metal Face object.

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
| `Item(index As Variant)` | [DelSMFace*](DelSMFace.md) | The items in a collection. |
| `Add([FaceType As FeaturePropertyConstants])` | [DelSMFace*](DelSMFace.md) | Adds an occurrence of the referenced object. |
