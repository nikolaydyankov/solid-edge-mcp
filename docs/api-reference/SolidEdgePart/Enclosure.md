<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Enclosure

## Enclosure

*dispinterface* · `{A62C7A3C-89D1-4273-92A9-EA5190F4851C}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Shape` | `Double` | read/write |  |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `FromPlane` | `Object` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `EditSimplifyEnclosure(numInputs As Long, Occurrences As SAFEARRAY(Object)*, RefPlane As Object, EncloseType As EnclosureTypeConstant)` | `void` |  |
| `EditLocalSimplifyEnclosure(numInputs As Long, TopologyProxies As SAFEARRAY(Object)*, RefPlane As Object, EncloseType As EnclosureTypeConstant)` | `void` |  |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` |  |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetTopologyParents([out] NumTopologyParents As Long*, [in,out] TopologyParents As SAFEARRAY(Object)*)` | `void` |  |
