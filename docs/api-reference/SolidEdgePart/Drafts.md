<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Drafts

## Drafts

*dispinterface* · `{D972B91C-A413-11CE-818E-0800363A1E02}`

A collection of Draft objects.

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
| `Item(index As Variant)` | [Draft*](Draft.md) | The items in a collection. |
| `Add(DraftPlane As Object, NumberOfFaceSets As Long, FaceSetArray As Variant, DraftAngleArray As Variant, DraftSide As FeaturePropertyConstants)` | [Draft*](Draft.md) | Adds an occurrence of the referenced object. |
