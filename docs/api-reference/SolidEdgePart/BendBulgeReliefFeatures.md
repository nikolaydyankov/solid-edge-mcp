<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / BendBulgeReliefFeatures

## BendBulgeReliefFeatures

*dispinterface* · `{EDCB3F19-0C71-4419-86C5-0F9CBF527443}`

Collection of Bulge Relief Features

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
| `Item(index As Variant)` | [BendBulgeReliefFeature*](BendBulgeReliefFeature.md) |  |
| `Add(numReliefs As Long, FacesArray As SAFEARRAY(Object)*, endVertexArray As SAFEARRAY(Object)*, dBRRadius As Double, dBRWidth As Double, dBRDepth As Double, BRType As FeaturePropertyConstants)` | [BendBulgeReliefFeature*](BendBulgeReliefFeature.md) | Add a Bulge Relief Feature |
