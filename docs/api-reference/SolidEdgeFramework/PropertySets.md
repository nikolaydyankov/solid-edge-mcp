<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / PropertySets

## PropertySets

*dispinterface* · `{AED8FE5F-3129-11D1-BC83-0800360E1E02}`

A collection of PropertySet objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(vIndex As Variant)` | [Properties*](Properties.md) | The items in a collection. |
| `Save()` | `void` | Saves the referenced object. |
