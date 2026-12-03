<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RecoveredBodies

## RecoveredBodies

*dispinterface* · `{74BC04A4-2AA7-4DBD-BBB0-0AC983AA5DA0}`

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
| `Item(index As Variant)` | [RecoveredBody*](RecoveredBody.md) |  |
| `Add(NumberOfSurfaces As Long, SurfaceArray As SAFEARRAY(Object)*)` | [RecoveredBody*](RecoveredBody.md) |  |
