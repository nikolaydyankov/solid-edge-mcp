<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BooleanFeatures

## BooleanFeatures

*dispinterface* · `{2C400E60-01FD-11D3-90C7-080036807603}`

Represents a collection of BooleanFeature objects.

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
| `Item(index As Variant)` | [BooleanFeature*](BooleanFeature.md) | The items in a collection. |
| `Add(NumberOfTools As Long, Tools As Variant, Function As BooleanFeatureConstants, [PlaneSide As Variant])` | [BooleanFeature*](BooleanFeature.md) | Adds an occurrence of the referenced object. |
