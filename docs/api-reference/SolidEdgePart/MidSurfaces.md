<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MidSurfaces

## MidSurfaces

*dispinterface* · `{DB02C60C-8676-486E-9E8C-D9AAC8DCE51E}`

Represents a collection of MidSurface objects.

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
| `Item(index As Variant)` | [MidSurface*](MidSurface.md) | The items in a collection. |
| `Add(dOffsetValue As Double, RefLayer As Long)` | [MidSurface*](MidSurface.md) | Adds an occurrence of the referenced object. |
| `AddByBody(BodyReference As Object, dOffsetValue As Double, RefLayer As Long)` | [MidSurface*](MidSurface.md) | Adds an occurrence of the referenced object. |
