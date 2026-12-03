<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeLoadCases

## GenerativeLoadCases

*dispinterface* · `{A4E82E7F-5CE4-4C05-B315-7491F6EA2C12}`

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
| `Item(index As Variant)` | [GenerativeLoadCase*](GenerativeLoadCase.md) | The items in a collection. |
| `Add()` | [GenerativeLoadCase*](GenerativeLoadCase.md) | Adds a Generative Design load case. |
| `AddLoadToAllLoadCases(Load As Object)` | `void` | Adds a load to all load cases. |
| `AddConstraintToAllLoadCases(Constraint As Object)` | `void` | Adds a constraint to all load cases. |
| `RemoveLoadFromAllLoadCases(Load As Object)` | `void` | Removes a load from all load cases. |
| `RemoveConstraintFromAllLoadCases(Constraint As Object)` | `void` | Removes a constraint from all load cases. |
| `DeleteAllLoadCases()` | `void` | Deletes all load cases. Since there an active load case is always required, a new one is created after all have been deleted. |
