<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Properties

## Properties

*dispinterface* · `{AED8FE61-3129-11D1-BC83-0800360E1E02}`

A collection of Property objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Name` | `String` | read-only | Returns the name of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(vIndex As Variant)` | [Property*](Property.md) | The items in a collection. |
| `Save()` | `void` | Saves the referenced object. |
| `Add(Name As Variant, Value As Variant)` | [Property*](Property.md) | Adds an occurrence of the referenced object. |
| `PropertyByID(vIndex As Variant)` | [Property*](Property.md) | Uses the specified Property ID to return the Property object for the referenced object. |
