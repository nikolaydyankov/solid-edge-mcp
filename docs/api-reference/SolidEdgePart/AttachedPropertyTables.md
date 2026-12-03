<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AttachedPropertyTables

## AttachedPropertyTables

*dispinterface* · `{A6BB4444-F647-11D2-BDB9-08003641AB02}`

Represents a collection of AttachedPropertyTable objects.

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
| `Item(index As Variant)` | [AttachedPropertyTable*](AttachedPropertyTable.md) | The items in a collection. |
| `Add(PropertyTableDefinition As PropertyTableDefinition*, NumObjects As Long, [in,out] SelectFilter As SAFEARRAY(PropertyFilterTypeConstants)*, [in,out] AttachedTo As SAFEARRAY(Object)*, [Name As Variant])` | [AttachedPropertyTable*](AttachedPropertyTable.md) | Adds an occurrence of the referenced object. |
