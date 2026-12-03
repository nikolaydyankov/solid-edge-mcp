<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MountingBoss2dCollection

## MountingBoss2dCollection

*dispinterface* · `{2C0D1F41-004B-4084-89F1-0EEFF87FDC67}`

A collection of MountingBoss2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [MountingBoss2d*](MountingBoss2d.md) | The items in a collection. |
| `Add(XCenter As Double, YCenter As Double)` | [MountingBoss2d*](MountingBoss2d.md) | Adds an occurrence of the referenced object. |
