<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAddIns

## ISEAddIns

*interface* · `{A50D497C-288A-11D2-B586-080036E8B802}`

A collection of AddIn objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AddIn](AddIn.md) | The items in a collection. |
| `Update()` | `void` | Updates the referenced object. |
