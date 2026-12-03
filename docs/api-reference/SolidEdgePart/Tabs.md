<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Tabs

## Tabs

*dispinterface* · `{B8018D73-4319-11D0-AC1E-080036FD1802}`

A collection of Tab objects.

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
| `Item(index As Variant)` | [Tab*](Tab.md) | The items in a collection. |
| `AddTab(Profile As Profile*, ProfileSide As FeaturePropertyConstants)` | [Tab*](Tab.md) | Adds a Tab feature to a Sheet Metal part. |
