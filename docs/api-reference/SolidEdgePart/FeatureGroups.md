<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FeatureGroups

## FeatureGroups

*dispinterface* · `{77CAF533-5EEC-446A-912D-D4E27F7B3F65}`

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
| `Item(index As Variant)` | [FeatureGroup*](FeatureGroup.md) |  |
| `AddFeatureGroupsByRange(FirstFeature As Object, LastFeature As Object)` | [FeatureGroup*](FeatureGroup.md) |  |
| `AddFeatureGroupsBySet(NumOfFeatures As Long, FeatureArray As SAFEARRAY(Object)*)` | [FeatureGroup*](FeatureGroup.md) |  |
