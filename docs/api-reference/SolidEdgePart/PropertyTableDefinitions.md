<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PropertyTableDefinitions

## PropertyTableDefinitions

*dispinterface* · `{00AD18F2-F622-11D2-BDB9-08003641AB02}`

Represents a collection of PropertyTableDefinition objects.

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
| `Item(index As Variant)` | [PropertyTableDefinition*](PropertyTableDefinition.md) | The items in a collection. |
| `Add(TableName As String)` | [PropertyTableDefinition*](PropertyTableDefinition.md) | Adds an occurrence of the referenced object. |
| `AddFromTemplate(TableName As String, [Overwrite As Variant])` | [PropertyTableDefinition*](PropertyTableDefinition.md) | Adds a PropertyTableDefinition to the PropertyTableDefinitions collection. |
