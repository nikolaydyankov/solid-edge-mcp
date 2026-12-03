<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AsmGussetPlate

## AsmGussetPlate

*dispinterface* · `{5F816ED5-9258-4E71-BD4E-5A21AFF94656}`

Gusset Plate Occurance

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `IsGussetPlate` | `Boolean` | read-only | Return true if this is gusset plate |
| `Thickness` | `Double` | read/write | the gusset plate thickness |
| `ValueD1` | `Double` | read/write | the gusset plate alignment lenght on face one |
| `ValueD2` | `Double` | read/write | the gusset plate alignment lenght on face two |
| `Offset` | `Double` | read/write | the gusset plate offset |
| `Alignment` | [GussetPlateAlignmentConstants](enums.md#gussetplatealignmentconstants) | read/write | the gusset plate alignment |
| `ThicknessDir` | [GussetPlateThicknessDirConstants](enums.md#gussetplatethicknessdirconstants) | read/write | the gusset plate thickness direction |
| `Material` | `String` | read/write | the gusset plate material applied |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `EditFace(BaseFaces As SAFEARRAY(Object)*, [PlanerEntity As Object], [[out] enumForGussetplateErrorCode As GussetPlateErrorCode*])` | `void` | the face input for gusset plate |
