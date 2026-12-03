<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeLoads

## GenerativeLoads

*dispinterface* · `{EC6C6EAE-2C40-4690-8BF2-9D1770BE4758}`

A collection of Generative Design load objects.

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
| `Item(index As Variant)` | [GenerativeLoad*](GenerativeLoad.md) | The items in a collection. |
| `Add(LoadType As GenerativeLoadTypeConstants)` | [GenerativeLoad*](GenerativeLoad.md) | Adds a Generative Design load. |
