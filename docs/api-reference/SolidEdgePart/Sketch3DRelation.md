<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Sketch3DRelation

## Sketch3DRelation

*dispinterface* · `{713D3BC7-6AF6-4E57-9FA3-D75B921E1D01}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [Sketch3DRelationTypeConstants](enums.md#sketch3drelationtypeconstants) | read-only |  |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Delete()` | `void` |  |
| `ParentGeoms([in,out] PatentGeoms As SAFEARRAY(Object)*, [in,out] KeyPointTypeArray As SAFEARRAY(Sketch3DKeypointType)*)` | `void` |  |
