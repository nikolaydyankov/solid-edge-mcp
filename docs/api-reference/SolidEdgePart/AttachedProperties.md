<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AttachedProperties

## AttachedProperties

*dispinterface* · `{F33ED6E1-F67B-11D2-BDB9-08003641AB02}`

Represents a collection of AttachedProperty objects.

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
| `Item(index As Variant)` | [AttachedProperty*](AttachedProperty.md) | The items in a collection. |
