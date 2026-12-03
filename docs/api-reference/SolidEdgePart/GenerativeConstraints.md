<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeConstraints

## GenerativeConstraints

*dispinterface* · `{6EC39FFA-CA5F-4797-83DE-A389F99C8976}`

A collection of Generative Design constraint objects.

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
| `Item(index As Variant)` | [GenerativeConstraint*](GenerativeConstraint.md) | The items in a collection. |
| `Add(ConstraintType As GenerativeConstraintTypeConstants)` | [GenerativeConstraint*](GenerativeConstraint.md) | Adds a Generative Design constraint. |
