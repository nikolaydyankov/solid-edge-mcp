<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / UnitedBodies

## UnitedBodies

*dispinterface* · `{EF78AFD2-989B-4C5D-A43C-BD31FD74B979}`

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
| `Item(index As Variant)` | [UnitedBody*](UnitedBody.md) |  |
| `Add(NumberOfSurfaces As Long, SurfaceArray As SAFEARRAY(Object)*)` | [UnitedBody*](UnitedBody.md) |  |
