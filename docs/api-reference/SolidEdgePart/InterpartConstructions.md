<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / InterpartConstructions

## InterpartConstructions

*dispinterface* · `{1B73DCA5-BD5D-11D3-A422-0004AC968F18}`

Represents a collection of InterpartConstruction objects.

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
| `Item(index As Variant)` | [InterpartConstruction*](InterpartConstruction.md) | The items in a collection. |
| `Add(AsmSource As Object)` | [InterpartConstruction*](InterpartConstruction.md) | Adds an occurrence of the referenced object. |
| `Add2(PartTarget As Object, AsmSource As Object)` | [InterpartConstruction*](InterpartConstruction.md) | Adds an InterpartConstruction object to the referenced collection. Allows you create an interpart construction without in-place activation. |
