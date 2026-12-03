<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Symbols

## Symbols

*dispinterface* · `{77BAB3CF-C118-11CE-A0C6-080036C91102}`

A collection of Symbol objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `Add(insertionType As Long, filePath As String, x As Double, y As Double, [z As Variant])` | [Symbol2d*](Symbol2d.md) | Adds an occurrence of the referenced object. |
| `InsertSymbolAsGeometry(filePath As String, dOriginX As Double, dOriginY As Double)` | `void` | Inserts a symbol as geometry. |
